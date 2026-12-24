#!/usr/bin/env python3
# SPDX-License-Identifier: MulanPSL-2.0
"""Export package lists from the final scope and review decisions."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scanner.core import json_save


def main():
    home = Path(__file__).resolve().parents[1]
    scope = json.loads((home / 'data/scope.json').read_text())
    reviews = json.loads((home / 'data/reviews.json').read_text())['packages']
    initial = set(scope['initial_candidates_243'])
    capability = set(scope['reviewed_capability_36'])
    final = set(scope['final_candidates_29'])
    assert len(initial) == 243 and initial == set(reviews)
    assert len(capability) == 36 and capability <= initial
    assert len(final) == 29 and final <= capability
    assert final == capability - set(scope['static_support_exclusions_2']) - set(scope['deferred_4']) - set(scope['build_reproduction_exclusions_1'])
    assert final == set(scope['modified_recipe_candidates_26']) | set(scope['validation_only_3'])
    for key, names in scope.items():
        if not isinstance(names, list):
            continue
        json_save(home / 'curated' / (key + '.json'), {'packages': names, 'count': len(names)})
        (home / 'curated' / (key + '.txt')).write_text('、'.join(names) + '\n', encoding='utf-8')
    print(json.dumps({'initial_candidates': len(initial), 'reviewed_capability': len(capability), 'final_candidates': len(final)}))


if __name__ == '__main__':
    main()
