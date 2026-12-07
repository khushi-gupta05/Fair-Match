import unittest
from fairmatch.hybrid_v2 import requirements,score

class ContextTests(unittest.TestCase):
    def test_expected(self):
        r=requirements('Candidates should demonstrate practical experience with Python and SQL.')
        self.assertEqual({x['level'] for x in r},{'expected'})
        self.assertEqual({x['name'] for x in r},{'python','sql'})
    def test_levels(self):
        for text,level in [('Python required.','mandatory'),('Python preferred.','optional'),('Python is our tool.','unknown'),('Python is not required.','unknown'),('Python required but optional.','unknown')]:
            self.assertTrue(all(r['level']==level for r in requirements(text)))
    def test_unknown_and_normalization(self):
        r=score('Python','Candidates should demonstrate Python and SQL.',.5)
        self.assertIsNone(r['components']['skills']);self.assertEqual(r['score'],.75)
        self.assertEqual(r['mandatory_status'],'none_recognized');self.assertEqual(r['missing_requirement_penalty'],0)
        r=score('Python SQL','Candidates should demonstrate Python and SQL.',.5)
        self.assertAlmostEqual(r['score'],sum(r['contributions'].values()));self.assertEqual(r['components']['skills'],1)
    def test_dotted_alias(self):
        self.assertIn('node.js',{x['name'] for x in requirements('Candidates should demonstrate node.js.')})
    def test_all_twelve_jobs(self):
        from fairmatch.final_experiments import ROOT,read
        jobs={r['job_id']:r['job_text'] for r in read(ROOT/'results/fairmatch_ranked_results.csv')}
        self.assertEqual(len(jobs),12)
        for text in jobs.values():
            found=requirements(text)
            self.assertTrue(any(x['level']=='expected' and x['name']=='communication' for x in found))
            self.assertFalse(any(x['level']=='mandatory' for x in found))
            for x in found:self.assertIn(x['text'],text)
    def test_mandatory_missing_review_not_penalty(self):
        r=score('Python','SQL required.',.5)
        self.assertEqual(r['mandatory_status'],'review_needed')
        self.assertEqual(r['missing_requirement_penalty'],0)
        self.assertEqual(r['score'],.75)
