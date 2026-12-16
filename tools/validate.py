"""Offline case validation. Install requirements-dev.txt for JSON Schema checks."""
import json
import sys
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / 'plugins/data-governance-lab/skills/run-lab/references'
SCHEMA = json.loads((ROOT / "schema/case.schema.json").read_text())
Draft202012Validator.check_schema(SCHEMA)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def require(test, message):
    if not test:
        raise ValueError(message)


def validate(case):
    VALIDATOR.validate(case)
    people, records = case['people'], case['records']
    brief, model, rule = case['brief'], case['model'], case['rule']
    day = case['settings']['date']
    require(brief['initial'] in records, 'opening unavailable')
    for key, record in records.items():
        require(record['date'] <= day, f'{key} future record')
    for key, person in people.items():
        require(set(person['knows']) <= records.keys(), f'{key} knowledge')
        require(person['ref'] in people and person['ref'] != key, f'{key} referral')
    for conclusion, path in model['paths'].items():
        require(set(path) <= records.keys(), f'unreachable {conclusion}')
        require(conclusion.casefold() not in {x.casefold() for x in model['unknown']},
                'unavailable fact required')
    voices = {q['who'] for q in case['learning']['challenges']}
    require(len(voices) == 2 and voices <= people.keys(), 'defense speakers')
    require(len(case['decision']['options']) == len(case['decision']['effects']), 'outcomes')
    if 'source' in rule:
        require(rule['source'] in records, 'rule source')
        if rule['mode'] in ('hypothetical', 'internal'):
            require('fictional' in records[rule['source']]['status'].lower(), 'fiction label')
    for source in rule.get('sources', []):
        require(source['checked'] <= date.today().isoformat(), 'future verification')
        if source['kind'] == 'law':
            require(source['effective'] <= day, 'future law used as binding')


def load(path):
    def unique(pairs):
        require(len(dict(pairs)) == len(pairs), 'duplicate JSON key')
        return dict(pairs)
    case = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    validate(case)
    return case


if __name__ == '__main__':
    seen = set()
    for path in sorted(map(Path, sys.argv[1:]) if sys.argv[1:] else REF.glob('*.json')):
        case = load(path)
        require(case['id'] not in seen, 'duplicate case ID')
        seen.add(case['id'])
        print(case['id'], case['title'])
    require(seen, 'no cases')
