"""Enumerate the Boolean valuations used in Y03-SEVGI-01 §11.

This is an analytical calculation, not a psychological simulation or an experiment.
Run from any directory; the JSON result is written beside the article's audit files.
"""
from itertools import product
from pathlib import Path
import json


def calculate():
    valuations = [dict(zip(('S', 'G', 'T', 'A'), values))
                  for values in product((False, True), repeat=4)]
    implications = {
        'S => G': lambda v: not v['S'] or v['G'],
        'S => T': lambda v: not v['S'] or v['T'],
        '(S and G) => T': lambda v: not (v['S'] and v['G']) or v['T'],
        'T => A': lambda v: not v['T'] or v['A'],
        'G => S': lambda v: not v['G'] or v['S'],
    }
    return {
        'schema': 'zanistarast.sevgi-logical-valuations.v1',
        'article_id': 'Y03-SEVGI-01',
        'variables': {
            'S': 'Affection toward a particular person or object; not ontological or mature love in full.',
            'G': 'Presently appropriate, fallible reasons; truth is not included by definition.',
            'T': 'The proposition is true.',
            'A': 'The use is good under an explicit norm.',
        },
        'valuation_count': len(valuations),
        'valuations': valuations,
        'implications': [
            {'formula': name, 'countervaluation_count': sum(not fn(v) for v in valuations),
             'countervaluations': [v for v in valuations if not fn(v)]}
            for name, fn in implications.items()
        ],
        'interpretation': 'Unrestricted entailment is absent without further premises. Counts are not empirical error rates.',
        'ontological_love_refuted': False,
        'psychological_or_causal_independence_asserted': False,
        'new_empirical_data': False,
    }


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    output = root/'08-yayin-hazirligi/Y03-SEVGI-01-TAM-METIN-2026-11-13/MANTIK-DEGERLEMELERI.json'
    result = calculate()
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({row['formula']: row['countervaluation_count'] for row in result['implications']}))
