"""Local bilingual dataset quality checks. Python 3.10+."""
import argparse
import csv
import json
import unicodedata
from collections import Counter
from pathlib import Path

FIELDS = {'id', 'source', 'target', 'source_lang', 'target_lang'}

def normalize(value):
    return ' '.join(unicodedata.normalize('NFKC', value).casefold().split())

EXPECTED_SCRIPT = {'en': 'LATIN', 'hi': 'DEVANAGARI', 'ur': 'ARABIC'}


def unexpected_script(value, language):
    """Flag text in a known language when its expected script is absent."""
    expected = EXPECTED_SCRIPT.get(language.split('-')[0])
    if not expected:
        return False
    letters = [char for char in value if char.isalpha()]
    return bool(letters) and not any(
        unicodedata.name(char, '').startswith(expected + ' ') for char in letters
    )


def audit(path):
    issues, ids, pairs, languages = [], set(), set(), Counter()
    total = 0
    with open(path, encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        if not FIELDS.issubset(reader.fieldnames or []):
            raise ValueError('Required columns: ' + ', '.join(sorted(FIELDS)))
        for line, row in enumerate(reader, 2):
            total += 1
            flags = []
            if None in row or any(v is None for v in row.values()):
                flags.append('malformed_row')
            values = {k: (row.get(k) or '').strip() for k in FIELDS}
            for k in sorted(FIELDS):
                if not values[k]: flags.append('missing_' + k)
            key = values['id']
            if key and key in ids: flags.append('duplicate_id')
            if key: ids.add(key)
            s, t = normalize(values['source']), normalize(values['target'])
            sl, tl = values['source_lang'].lower(), values['target_lang'].lower()
            if unexpected_script(values['source'], sl):
                flags.append('unexpected_source_script')
            if unexpected_script(values['target'], tl):
                flags.append('unexpected_target_script')
            pair = (sl, tl, s, t)
            if s and t:
                if pair in pairs: flags.append('duplicate_pair')
                pairs.add(pair)
                if s == t and sl != tl: flags.append('identical_cross_language_text')
                if max(len(s), len(t)) > 4 * min(len(s), len(t)) and max(len(s), len(t)) > 40:
                    flags.append('length_imbalance')
            if sl and tl: languages[f'{sl}->{tl}'] += 1
            if flags: issues.append({'record': line - 1, 'flags': flags})
    return {'records': total, 'flagged_records': len(issues), 'language_pairs': dict(languages), 'issues': issues}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        if args.output and args.output.resolve() == args.input.resolve():
            raise ValueError('Output must differ from input')
        result = audit(args.input)
        report = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output: args.output.write_text(report + '\n', encoding='utf-8')
        else: print(report)
        return 1 if result['flagged_records'] else 0
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f'Error: {exc}\n')

if __name__ == '__main__':
    raise SystemExit(main())
