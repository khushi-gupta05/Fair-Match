import sys,unittest,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src'))
from fairmatch.hybrid import score,structured
from fairmatch.pipeline import rank_candidates
from fairmatch.data_validation import read_csv

class PipelineTests(unittest.TestCase):
    def test_unknown_is_not_zero(self):
        s=score('Engineer','Python required',.4)
        self.assertIsNone(s['components']['skills']); self.assertAlmostEqual(s['score'],.7)
        self.assertTrue(s['mandatory_review_needed'])
    def test_contributions(self):
        s=score('Python','Python required',.4)
        self.assertAlmostEqual(s['score'],sum(s['contributions'].values()))
    def test_experience_domain_and_no_double_count(self):
        s=score('5 years Python','3 years Python required',.5)
        self.assertEqual(s['components']['experience'],1); self.assertIsNone(s['components']['skills'])
        self.assertIsNone(score('5 years Java','3 years Python required',.5)['components']['experience'])
    def test_degree_no_school_proxy(self):
        self.assertEqual(score("Bachelor's degree","Bachelor required",.5)['components']['qualifications'],1)
        self.assertIsNone(score('elite_school','Bachelor required',.5)['components']['qualifications'])
    def test_negation_optional(self):
        self.assertEqual(structured('No Python; Java optional'),[])
    def test_invalid_cosine(self):
        with self.assertRaises(ValueError): score('','',float('nan'))
    def test_actual_cached_pipeline(self):
        rows=read_csv(ROOT/'results/fairmatch_ranked_results.csv').rows[:80]
        snapshot=copy.deepcopy(rows)
        for mode,column in [('lexical','tfidf_rank'),('semantic','transformer_rank')]:
            out=rank_candidates(rows,mode)
            self.assertEqual([r['candidate_id'] for r in out],[r['candidate_id'] for r in sorted(rows,key=lambda r:int(r[column]))])
        for policy in ('baseline','equal','proportional'):
            out=rank_candidates(rows,'hybrid',policy)
            self.assertEqual(len(out),80); self.assertEqual(len({r['candidate_id'] for r in out}),80)
            for r in out: self.assertAlmostEqual(r['ranking_score'],sum(r['hybrid_components']['contributions'].values()))
        self.assertEqual(rows,snapshot)
