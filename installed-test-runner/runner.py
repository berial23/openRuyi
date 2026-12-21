#!/usr/bin/env python3
"""Run installed test commands from trusted package manifests or RPM inventories."""
import argparse
import configparser
import fnmatch
import json
import math
import os
import platform
import re
import shlex
import signal
import subprocess
import sys
import tempfile
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def seconds(value):
    check(type(value) in (float, int) and math.isfinite(value) and value > 0,
          "timeout must be a positive, finite number")
    return value


@dataclass
class Case:
    package: str
    name: str
    command: list
    environment: dict
    cwd: Path
    timeout: float
    source: Path
    blocked: str = ""
    reason: str = ""


def valid_string(value):
    return isinstance(value, str) and "\0" not in value


def make_case(package, row, source, cwd, inventory=False):
    check(isinstance(row, dict), "invalid case")
    if not inventory:
        check(not row.keys() - {"name", "command", "environment", "cwd", "timeout"},
              "unknown case field in " + str(source))
    name = row.get("name")
    check(valid_string(name) and name.strip(), "missing case name")
    status = row.get("status", "PENDING")
    check(isinstance(status, str) and (status == "PENDING" or status.startswith("BLOCKED_")),
          f"{name}: expected a pre-run inventory")
    blocked = "" if status == "PENDING" else status
    command = row.get("command")
    check(isinstance(command, list) and all(map(valid_string, command))
          and (blocked or (command and command[0])), f"{name}: invalid command")
    env = row.get("environment", {})
    check(isinstance(env, dict) and all(k and "=" not in k and valid_string(k)
                                      and valid_string(v) for k, v in env.items()),
          f"{name}: invalid environment")
    folder = row.get("cwd", ".")
    check(valid_string(folder) and folder, f"{name}: invalid cwd")
    return Case(package, name, command, env, cwd / folder, seconds(row.get("timeout", 300)),
                source, blocked, row.get("reason", blocked))


def descriptors(package, root):
    paths = sorted(root.rglob("*.test"))
    check(paths, f"no .test descriptors in {root}")
    for path in paths:
        cfg = configparser.ConfigParser(interpolation=None)
        cfg.read_string(path.read_text(encoding="utf-8"), source=str(path))
        check(cfg.has_option("Test", "Exec"), f"{path}: missing [Test] Exec")
        test = cfg["Test"]
        env = {}
        for part in test.get("TestEnvironment", "").split(";"):
            if part:
                key, value = part.split("=", 1)
                env[key] = value
        yield make_case(package, {"name": str(path.relative_to(root)),
                                  "command": shlex.split(test["Exec"]),
                                  "environment": env}, path, Path.cwd())


def matches(value, patterns):
    return not patterns or any(fnmatch.fnmatchcase(value, p) for p in patterns)


def discover(args):
    for item in args.inventory:
        package, sep, filename = item.partition("=")
        check(package and sep and filename, "expected --inventory PACKAGE=PATH")
        if not matches(package, args.package):
            continue
        path = Path(filename).resolve()
        data = json.loads(path.read_text(encoding="utf-8"))
        check(isinstance(data, dict) and isinstance(data.get("entries"), list),
              f"{path}: missing inventory entries")
        for row in data["entries"]:
            yield make_case(package, row, path, Path.cwd(), inventory=True)

    for item in args.suite:
        location = Path(item).resolve()
        paths = sorted(location.glob("*.json")) if location.is_dir() else [location]
        for path in paths:
            data = json.loads(path.read_text(encoding="utf-8"))
            check(isinstance(data, dict) and data.get("version") == 1
                  and not data.keys() - {"version", "package", "cases", "descriptors"},
                  f"{path}: expected a version 1 suite")
            package = data.get("package")
            check(valid_string(package) and package.strip(), f"{path}: missing package")
            if not matches(package, args.package):
                continue
            rows = data.get("cases", [])
            check(isinstance(rows, list) and (rows or data.get("descriptors")),
                  f"{path}: expected cases or descriptors")
            for row in rows:
                yield make_case(package, row, path, path.parent)
            if "descriptors" in data:
                root = data["descriptors"]
                check(valid_string(root) and root, f"{path}: invalid descriptors directory")
                yield from descriptors(package, path.parent / root)


def select(args):
    selected = {}
    for case in discover(args):
        key = case.package, case.name
        if matches(case.name, args.case):
            check(key not in selected, f"duplicate case {key}")
            selected[key] = case
    check(selected, "no matching installed tests")
    return [selected[key] for key in sorted(selected)]


def terminate_group(process, grace_s=0.3):
    # Keep the leader unreaped during the grace period so the PGID cannot be reused.
    signals = (signal.SIGTERM, signal.SIGKILL) if grace_s else (signal.SIGKILL,)
    for sig in signals:
        try:
            os.killpg(process.pid, sig)
        except ProcessLookupError:
            break
        except PermissionError:
            # Darwin may return EPERM when TERM left only a zombie in the group.
            if sys.platform != 'darwin' or sig != signal.SIGKILL or not grace_s or process.poll() is None:
                raise
            try:
                os.killpg(process.pid, 0)
            except ProcessLookupError:
                break
            raise
        if sig == signal.SIGTERM:
            time.sleep(grace_s)
    process.wait()


def wait_for_case(process, timeout, stop, *, timeout_grace_s=0.3):
    deadline = time.monotonic() + timeout
    while not stop.is_set():
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        try:
            code = process.wait(timeout=min(remaining, 0.25))
            return {0: "PASS", 77: "SKIP"}.get(code, "FAIL")
        except subprocess.TimeoutExpired:
            pass
    cancelled = stop.is_set()
    terminate_group(process, 0.3 if cancelled else timeout_grace_s)
    return "CANCELLED" if cancelled else "TIMEOUT"


# Match the installed acceptance harness for TAP and GoogleTest suites that exit 0.
FAILURE = re.compile(rb"^\s*(?:not ok\b(?!.*#\s*(?:SKIP|TODO)\b)|"
                     rb"\[\s*FAILED\s*\]\s+[1-9]\d*\s+tests?\b|Bail out!)", re.I)


def execute(index, case, folder, override, stop):
    log_path = folder / f"{index:05d}.log"
    timeout = override if override is not None else case.timeout
    started = timestamp()
    before = time.monotonic()
    code = None
    reason = case.reason
    with log_path.open("wb") as log:
        if case.blocked:
            status = "BLOCKED"
        elif stop.is_set():
            status = "CANCELLED"
        else:
            work = folder / f"{index:05d}"
            work.mkdir()
            env = {**os.environ, **case.environment, "OPENRUYI_TEST_WORKDIR": str(work)}
            try:
                process = subprocess.Popen(case.command, cwd=case.cwd, env=env,
                                           stdin=subprocess.DEVNULL, stdout=log,
                                           stderr=subprocess.STDOUT, start_new_session=True)
            except OSError as exc:
                status, reason = "ERROR", str(exc)
            else:
                status = wait_for_case(process, timeout, stop)
                code = process.returncode
                if status == "PASS":
                    with log_path.open("rb") as output:
                        if any(FAILURE.match(line) for line in output):
                            status, reason = "FAIL", "failure reported in test output"
        if status in ("TIMEOUT", "CANCELLED"):
            reason = f"timeout after {timeout}s" if status == "TIMEOUT" else "interrupted"
        if reason:
            log.write(f"\n[runner] {reason}\n".encode())
    return dict(package=case.package, name=case.name, source=str(case.source),
                status=status, reason=reason, blocked_category=case.blocked or None,
                exit_code=code, started_at=started, timeout_s=timeout,
                duration_s=round(time.monotonic() - before, 6), log_path=log_path.name)


def run(args, cases):
    parent = Path(args.output).resolve()
    parent.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix="run-", dir=parent))
    print(folder, flush=True)
    started = timestamp()
    stop = threading.Event()
    previous = {sig: signal.signal(sig, lambda *_: stop.set())
                for sig in (signal.SIGINT, signal.SIGTERM)}
    try:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            tasks = [pool.submit(execute, i, case, folder, args.timeout, stop)
                     for i, case in enumerate(cases, 1)]
            results = [task.result() for task in tasks]
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
    counts = Counter(row["status"] for row in results)
    report = dict(version=1, architecture=platform.machine(), started_at=started,
                  finished_at=timestamp(), total=len(results), counts=counts, results=results)
    tmp = folder / "results.tmp"
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(folder / "results.json")
    print(json.dumps(counts, sort_keys=True))
    if stop.is_set():
        return 130
    return int(any(s in counts for s in ("ERROR", "FAIL", "TIMEOUT", "BLOCKED")))


def main():
    # Native replay uses the same process-group controller in a disposable container.
    if sys.argv[1:2] == ["native"]:
        if not Path(__file__).resolve().with_name("native.py").is_file():
            raise SystemExit("native requires the bundled Podman adapter. See README.md.")
        import native
        return native.main(sys.argv[2:])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", action="append", default=[], metavar="FILE_OR_DIR")
    parser.add_argument("--inventory", action="append", default=[], metavar="PACKAGE=FILE")
    parser.add_argument("--package", action="append", default=[], help="package glob")
    parser.add_argument("--case", action="append", default=[], help="case name glob")
    parser.add_argument("--list", action="store_true", help="list without launching commands")
    parser.add_argument("--timeout", type=float, help="override per-case timeout in seconds")
    parser.add_argument("-j", "--jobs", type=int, default=1)
    parser.add_argument("--output", default="test-results")
    args = parser.parse_args()
    if not args.suite and not args.inventory:
        args.suite = ["/usr/share/openruyi/installed-tests"]
    try:
        check(args.jobs > 0, "jobs must be positive")
        if args.timeout is not None:
            seconds(args.timeout)
        cases = select(args)
        if args.list:
            for case in cases:
                print(case.package, case.name, case.blocked or "READY", sep="\t")
            return 0
        return run(args, cases)
    except (ValueError, OSError, OverflowError, configparser.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
