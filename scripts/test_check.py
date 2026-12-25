import json
import re
import unittest
from pathlib import Path
from check import D, audit, sib_base

ROOT = Path(__file__).resolve().parents[1]


class AuditTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT/'example.json').read_text(encoding='utf8'))

    def test_example(self):
        r = audit(self.data)
        self.assertEqual(r['算术问题'], [])
        self.assertEqual((r['规则满载kg'], r['折后eb'], r['跑m每轮']), (543, 53620, 27))
        self.assertEqual(r['余槽']['右臂外'], 0)

    def test_rounding(self):
        self.assertEqual([sib_base(D(c), D(100)) for c in (99,100,179,180,279,280)], [-1,0,0,1,1,2])

    def test_limits(self):
        self.data['SP'] = 65
        self.data['清单'].append({'编号':'X','位置':{'右臂外':0.25},'可卸':True,'kg':900,'eb':0})
        self.assertEqual(len(audit(self.data)['算术问题']), 4)

    def test_carry(self):
        item = {'编号':'Y','位置':'手持','kg':137.5,'eb':0}
        self.data['清单'].append(item)
        self.assertEqual(audit(self.data)['携带后SIB'], 3)
        item['kg'] = 138
        self.assertEqual(audit(self.data)['携带后SIB'], 1)

    def test_links(self):
        for doc in ROOT.glob('*.md'):
            for path in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf8')):
                target, _, anchor = path.partition('#')
                linked = ROOT/target if target else doc
                self.assertTrue(linked.is_file(), path)
                if anchor:
                    titles = re.findall(r'^#+ (.+)$', linked.read_text(encoding='utf8'), re.M)
                    self.assertIn(anchor, [t.lower().replace(' ', '-') for t in titles])

    def test_catalog(self):
        guide = (ROOT/'MATCH.md').read_text(encoding='utf8')
        catalog = (ROOT/'references'/'动力装甲目录.txt').read_text(encoding='utf8')
        names = re.findall(r'动力甲名称 \| (.*?) \|', catalog)
        self.assertEqual(len(names), 6)
        for name in names + ['生命线', '兵卫']:
            self.assertIn('「'+name+'」', guide)


if __name__ == '__main__':
    unittest.main()
