"""Classify differences between two installed-test results."""


def difference_kind(row):
    """Explain strict mismatches without changing either side of the comparison."""
    before, after = row['expected_status'], row['status']
    if before == after == 'TIMEOUT':
        return '超时退出码变化'
    if before.startswith('PASS') and after.startswith('PASS') and row['exit_code'] == row['expected_exit_code']:
        return '通过项的子用例标记变化'
    if before.startswith('PASS') and after in ('FAIL', 'TIMEOUT', 'ERROR'):
        return '新增失败或超时'
    return '其他状态或退出码变化'
