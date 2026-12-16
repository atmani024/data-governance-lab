from copy import deepcopy
import itertools
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from jsonschema import ValidationError

from tools.build import CASES, FILES, PLUGIN, SKILL, ROOT, build
from tools.replay import Session, resolve, PRIORITY, TAGS
from tools.validate import load, validate, REF


def read(key):
    return load(REF / (key + '.json'))


class CaseTests(unittest.TestCase):
    def test_inventory(self):
        guide = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        self.assertEqual(set(CASES), {f.stem for f in REF.glob('*.json')})
        self.assertEqual(len({read(k)['id'] for k in CASES}), 7)
        for k in CASES:
            self.assertIn(k + '.json', guide)
            self.assertIn(read(k)['title'], guide)

    def test_reject_mutations(self):
        for path, value in [
            ('people.maya.ref', 'maya'), ('records.E2.date', '2028-01-01'),
            ('records.E2.date', '2026-02-31'), ('model.paths', {'Unknown':['X']}),
            ('model.paths', {'Original requester and intended purpose of the tile':['E2']}),
            ('brief.initial','X'), ('decision.effects', ['only']),
            ('rule',dict(mode='verified',reason='assumed',sources=[dict(url='no')])),
            ('records.E4.status','binding law'), ('learning.anchors',['A','B']),
            ('people.nora.knows',['X'])]:
            with self.subTest(path=path):
                case = read('board')
                target = case
                *parents, field = path.split('.')
                for parent in parents:
                    target = target[parent]
                target[field] = value
                with self.assertRaises((ValueError, ValidationError)):
                    validate(case)

    def test_release_and_knowledge(self):
        s = Session(read('board'))
        self.assertEqual(len(s.events), 1)
        self.assertNotIn('€1.92m', str(s.checkpoint()))
        with self.assertRaises(ValueError):
            s.testimony('maya', 'E5')
        with self.assertRaises(ValueError):
            s.release('lost-ticket')
        s.testimony('nora', 'E5')
        self.assertEqual(s.events[-1]['kind'], 'testimony')
        s.release('E5')
        s.release('E5')
        self.assertEqual(s.events[-1], s.events[-2])
        public = s.checkpoint()
        public['events'].clear()
        self.assertEqual(len(s.events), 4)

    def test_every_branch(self):
        # Exercise 20 named effects plus 7 defaults and three extra allocations.
        count = 0
        for key in CASES:
            case = read(key)
            original = deepcopy(case)
            options = [(m,{}) for m in case['decision']['options'] + ['default']]
            if key == 'dispatch':
                options[0] = ('book', dict(batch=TAGS[:4]))
                options.append(('book', dict(batch=sorted(PRIORITY))))
                options.append(('book', dict(batch=TAGS[:8])))
            if key == 'reuse':
                options = [('equal',dict(north=5)),('north',dict(north=8)),
                           ('south',dict(north=2)),('default',{}),('north',dict(north=6))]
            for move, params in options:
                with self.subTest(case=key, move=move):
                    s = Session(case)
                    for evidence in case['records']:
                        s.release(evidence)
                    self.assertNotIn('anchors', s.checkpoint())
                    with self.assertRaises(ValueError):
                        s.commit('override-approval')
                    s.commit(move, **params)
                    with self.assertRaises(ValueError):
                        s.commit(move, **params)
                    s.submit('Example submission')
                    s.reply('Example objection response')
                    with self.assertRaises(ValueError):
                        s.total([])
                    s.reply('Pass')
                    n = len(s.events)
                    self.assertEqual(s.total([(2,n-3),(1,n-3),(2,n-2),(0,n-1)]), 5)
                    with self.assertRaises(ValueError):
                        s.total([(2,0)]*4)
                    self.assertEqual(s.case, original)
                    count += 1
        self.assertEqual(count, 30)

    def test_score_grid(self):
        s = Session(read('lume'))
        s.submit('keep approved count')
        s.reply('hold named change')
        s.reply('defer for review')
        for marks in itertools.product(range(3), repeat=4):
            self.assertEqual(s.total(list(zip(marks, [2,2,2,4]))), sum(marks))
        for bad in (None, 3, -1, 1.5, True):
            with self.assertRaises(ValueError):
                s.total([(bad,2)]*4)

    def test_arithmetic(self):
        b = read('board')['model']['facts']
        self.assertEqual(b['booked']-b['pending'], b['tile'])
        self.assertEqual(b['tile']-b['reversed'], b['recognized'])
        f = read('catalogue')['model']['facts']
        self.assertEqual(f['starts'], f['abandoned'] + f['completed'])
        m = read('migration')['model']['facts']
        self.assertEqual(m['sourceActive']+m['cancelled'], m['targetActive']+m['targetCancelled'])
        self.assertEqual(m['targetActive']-m['sourceActive'],4)
        self.assertEqual(m['test'] + m['replay'], m['hours'])
        a = read('mandate')
        self.assertEqual(resolve(a,'both')['lapsed'], 0)
        self.assertEqual(resolve(a,'map')['lapsed'],120000)
        a['model']['facts']['budget'] -= 1
        with self.assertRaises(ValueError):
            resolve(a,'desk')

    def test_coverage(self):
        case = read('reuse')
        for n in range(-1,12):
            move = 'north' if n > 5 else 'south' if n < 5 else 'equal'
            if 2 <= n <= 8:
                self.assertEqual(resolve(case,move,north=n)['south'],10-n)
            else:
                with self.assertRaises(ValueError):
                    resolve(case,move,north=n)
        with self.assertRaises(ValueError):
            resolve(case,'north',north=3)

    def test_metadata(self):
        m = json.loads((PLUGIN/'.codex-plugin/plugin.json').read_text())
        self.assertRegex(m['version'], r'^\d+\.\d+\.\d+$')
        i = m['interface']
        for field, limit in [('shortDescription',30),('displayName',30),
                             ('longDescription',4000),('developerName',80)]:
            self.assertTrue(0 < len(i[field].strip()) <= limit)
        self.assertEqual(i['category'],'Education & Research')
        self.assertLessEqual(len(i['defaultPrompt']),3)
        self.assertEqual(len(set(i['defaultPrompt'])),len(i['defaultPrompt']))
        for prompt in i['defaultPrompt']:
            self.assertTrue(0 < len(prompt) <= 128 and '@' not in prompt)
        for field in ('logo','composerIcon'):
            raw = (PLUGIN/i[field]).read_bytes()
            width, height = struct.unpack('>II',raw[16:24])
            self.assertTrue(48 <= width == height <= 4096)

    def test_exact_package(self):
        with TemporaryDirectory() as name:
            out = Path(name)
            build(out)
            path = out/'data-governance-lab.zip'
            original = path.read_bytes()
            build(out)
            self.assertEqual(original, path.read_bytes())
            with ZipFile(path) as z:
                self.assertEqual(set(z.namelist()), {'LICENSE','assets/lab.png',
                    '.codex-plugin/plugin.json', *('skills/run-lab/'+f for f in FILES)})
                self.assertEqual(z.read('LICENSE'), (ROOT/'LICENSE').read_bytes())
