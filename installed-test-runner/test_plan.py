import unittest
import signal
import subprocess
import threading
from collections import Counter

from acceptance import restrict_entries
from compare import difference_kind
import json
from pathlib import Path
from runner import wait_for_case


class PlanTests(unittest.TestCase):
    def test_timeout_policy_preserves_process_status(self):
        for grace, sig in [(0, signal.SIGKILL), (0.3, signal.SIGTERM)]:
            with subprocess.Popen(['sh', '-c', 'sleep 5; exit 1'], start_new_session=True) as proc:
                status = wait_for_case(proc, 0.2, threading.Event(), timeout_grace_s=grace)
                self.assertEqual(status, 'TIMEOUT')
                self.assertEqual(proc.returncode, -sig)

    def test_strict_difference_categories(self):
        for before, after, old, new, category in [
            ('TIMEOUT', 'TIMEOUT', -9, -15, '超时退出码变化'),
            ('PASS_WITH_UPSTREAM_SKIPS', 'PASS', 0, 0, '通过项的子用例标记变化'),
            ('PASS', 'FAIL', 0, -6, '新增失败或超时'),
        ]:
            row = dict(expected_status=before, status=after, expected_exit_code=old, exit_code=new)
            self.assertEqual(difference_kind(row), category)

    def test_unique_paths_and_private_environments(self):
        for arch in ('x86_64', 'riscv64'):
            plan = json.loads((Path(__file__).parent / 'fixtures' / (arch + '.json')).read_text())
            count, paths = {'x86_64': (29, 3291), 'riscv64': (27, 3158)}[arch]
            self.assertEqual(len({p['package'] for p in plan}), count)
            self.assertEqual(sum(len(p['reference_paths']) for p in plan), paths)
            for package in plan:
                expected = Counter(package['reference_paths'])
                scheduled = Counter(name for suite in package['suites'] for name in suite['entries'])
                self.assertEqual(scheduled, expected)
                self.assertEqual(set(scheduled.values()), {1})
                if package['package'] == 'colord':
                    for suite in package['suites']:
                        inbox = any(arg.startswith('/var/lib/color/icc:') for arg in suite['command'])
                        daemon = any(e.endswith('/colord-daemon.test') for e in suite['entries'])
                        self.assertEqual(inbox, arch == 'riscv64' and daemon)
                if package['package'] in ('dbus', 'systemd'):
                    special = [name for suite in package['suites'] if suite['has_private_mount']
                               for name in suite['entries']]
                    counts = {'dbus': {'x86_64': 4, 'riscv64': 5},
                              'systemd': {'x86_64': 0, 'riscv64': 4}}
                    self.assertEqual(len(special), counts[package['package']][arch])

    def test_preparation_cannot_reschedule_a_case(self):
        entry = dict(path='/private', status='PENDING')
        other = dict(path='/default', status='PENDING')
        scope = dict(ENTRIES=[entry, other], inventory=lambda: None,
                     setup_common=lambda: entry.update(status='PENDING'))
        restrict_entries(scope, ['/default'])
        for step in ('inventory', 'setup_common'):
            scope[step]()
            self.assertEqual(entry['status'], 'NOT_SELECTED')
            self.assertEqual(other['status'], 'PENDING')


if __name__ == '__main__':
    unittest.main()
