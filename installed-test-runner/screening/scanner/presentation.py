# SPDX-License-Identifier: MulanPSL-2.0
"""Describe source input records in generated reports."""


def input_description(value):
    """Describe input scope while retaining hashes, paths and source identity."""
    if isinstance(value, list):
        return [input_description(item) for item in value]
    if not isinstance(value, dict):
        return value
    result = {}
    for key, item in value.items():
        if key == 'review_round':
            continue
        key = {'historical_extraction': 'configuration_extraction',
               'scope_group': 'input_group'}.get(key, key)
        if key == 'limitation':
            result['configuration_scope'] = '按输入记录中的配置文件集合读取，文件内容通过 SHA256 校验。'
        elif key == 'method':
            result[key] = '按 SHA256 记录的构建配置、本地 Source 文件和 SPEC 集合。'
        else:
            result[key] = input_description(item)
    return result
