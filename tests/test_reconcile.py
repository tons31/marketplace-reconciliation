import json, unittest
from pathlib import Path
from src.reconcile import reconcile
ROOT=Path(__file__).resolve().parents[1]
CAT=json.loads((ROOT/'datasets/catalog.json').read_text())
CASES=json.loads((ROOT/'datasets/cases.json').read_text())
class Tests(unittest.TestCase):
    def test_dataset(self):
        for case in CASES:
            with self.subTest(case=case):
                self.assertEqual(reconcile(case,CAT),{'status':case['expected'],'id':case['id']})
    def test_wrong_ai_candidate(self):
        self.assertEqual(reconcile(CASES[0],CAT,'P2')['status'],'manual_review')
    def test_duplicate(self):
        self.assertEqual(reconcile(CASES[0],CAT+[dict(CAT[0],id='P4')])['status'],'manual_review')
    def test_normalization_collision(self):
        self.assertEqual(reconcile(CASES[0],CAT+[{'id':'P4','sku':'DEMO101','color':'red'}])['status'],'manual_review')
    def test_empty_identifier(self):
        self.assertEqual(reconcile({'sku':'','color':'white'},CAT)['status'],'manual_review')
if __name__=='__main__': unittest.main()
