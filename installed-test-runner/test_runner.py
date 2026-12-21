import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

RUNNER = Path(__file__).resolve().with_name("runner.py")


class RunnerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.suites = self.root / "suites"
        self.suites.mkdir()

    def suite(self, package, cases):
        (self.suites / f"{package}.json").write_text(json.dumps(
            dict(version=1, package=package, cases=cases)))

    def cli(self, *args, code=0):
        proc = subprocess.run([sys.executable, str(RUNNER), "--suite", str(self.suites), *args],
                              cwd=self.root, capture_output=True, text=True, timeout=10)
        self.assertEqual(proc.returncode, code, proc.stderr)
        return proc.stdout

    def report(self, *args, code=0):
        folder = Path(self.cli(*args, code=code).splitlines()[0])
        data = json.loads((folder / "results.json").read_text())
        self.assertEqual(data["total"], len(data["results"]))
        for result in data["results"]:
            self.assertGreaterEqual(result["duration_s"], 0)
            result["log"] = (folder / result["log_path"]).read_text()
        return data

    def test_filter_list_and_script(self):
        (self.suites / "run.sh").write_text('echo "$1 $VAR"; echo err >&2; touch "$OPENRUYI_TEST_WORKDIR/ok"')
        self.suite("first", [dict(name="run/test", command=["sh", "run.sh", "a b"],
                                  environment={"VAR": "yes"}),
                             dict(name="other", command=["false"])])
        self.suite("second", [dict(name="run/test", command=["false"])])
        args = ["--package", "fi*", "--case", "run/*"]
        self.assertEqual(self.cli(*args, "--list"), "first\trun/test\tREADY\n")
        self.assertFalse((self.root / "test-results").exists())
        result = self.report(*args)["results"][0]
        self.assertEqual(result["log"], "a b yes\nerr\n")
        self.assertEqual(result["exit_code"], 0)
        self.report(*args)
        self.assertEqual(len(list(self.root.glob("test-results/run-*/00001/ok"))), 2)

    def test_outcomes(self):
        self.suite("pkg", [dict(name=k, command=v) for k, v in {
            "missing": ["/does/not/exist"], "failed": ["sh", "-c", "exit 5"],
            "skip": ["sh", "-c", "exit 77"], "tap": ["echo", "not ok 1"],
            "ok": ["echo", "not ok 2 # TODO"], "gtest": ["echo", "[ FAILED ] 1 test."]
        }.items()])
        report = self.report("-j", "2", code=1)
        self.assertEqual(report["counts"], dict(PASS=1, FAIL=3, SKIP=1, ERROR=1))
        rows = {r["name"]: r for r in report["results"]}
        self.assertEqual(rows["failed"]["exit_code"], 5)
        self.assertIsNone(rows["missing"]["exit_code"])
        self.assertEqual(rows["skip"]["exit_code"], 77)

    def test_timeout_kills_descendant_and_continues(self):
        marker = self.suites / "leaked"
        script = "echo begin; (trap '' TERM; sleep 0.9; touch leaked) & wait"
        self.suite("pkg", [dict(name="a", command=["sh", "-c", script], timeout=5),
                           dict(name="b", command=["true"])])
        a, b = self.report("--timeout", "0.2", code=1)["results"]
        self.assertEqual((a["status"], b["status"]), ("TIMEOUT", "PASS"))
        self.assertIn("begin", a["log"])
        time.sleep(0.6)
        self.assertFalse(marker.exists())

    def test_inventory_and_descriptor(self):
        root = self.suites / "installed-tests"
        root.mkdir()
        (root / "abc.test").write_text(
            "[Test]\nExec=sh -c 'echo \"$TEST\"'\nTestEnvironment=TEST=a=b;\n")
        (self.suites / "a.json").write_text(json.dumps(
            dict(version=1, package="a", descriptors="installed-tests")))
        inventory = self.root / "inventory.json"
        inventory.write_text(json.dumps(dict(entries=[
            dict(name="/bin/demo", command=["echo", "ran"], status="PENDING"),
            dict(name="manual", command=[], status="BLOCKED_MANUAL", reason="needs display")])))
        a, b, c = self.report("--inventory", f"b={inventory}", code=1)["results"]
        self.assertEqual((a["log"], b["log"]), ("a=b\n", "ran\n"))
        self.assertEqual((c["status"], c["reason"]), ("BLOCKED", "needs display"))
        self.assertIsNone(c["exit_code"])

    def test_invalid_before_execution(self):
        row = dict(name="one", command=["touch", "unexpected"])
        self.suite("pkg", [row])
        for args in (["--case", "none"], ["--timeout", "nan"], ["-j", "0"]):
            self.cli(*args, code=2)
        for bad in (row, dict(row, name="two", command="false"),
                    dict(row, name="two", timeout=-1)):
            self.suite("pkg", [row, bad])
            self.cli(code=2)
        self.assertFalse((self.suites / "unexpected").exists())


if __name__ == "__main__":
    unittest.main()
