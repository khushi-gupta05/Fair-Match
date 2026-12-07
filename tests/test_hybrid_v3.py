import unittest
from fairmatch.hybrid_v3 import score,job_requirements

class PartialTests(unittest.TestCase):
    def test_fixed_denominator_and_communication(self):
        job='Candidates should demonstrate Python and SQL. We expect communication.'
        a=score('Python',job,.5);b=score('Python SQL communication',job,.5)
        self.assertEqual(a['components']['skills'],.5);self.assertEqual(b['components']['skills'],1)
        self.assertEqual(a['counts']['skills']['assessable'],b['counts']['skills']['assessable'])
        self.assertEqual(a['counts']['skills']['unsupported'],1)
        self.assertEqual(a['missing_requirement_penalty'],0)
    def test_unknown_not_absent(self):
        r=score('Java','Python required.',.5)
        self.assertEqual(r['requirements'][0]['state'],'not_evidenced');self.assertEqual(r['components']['skills'],0)
        self.assertTrue(r['mandatory_review_needed'])
    def test_explicit_contradiction(self):
        r=score('No experience with Python.','Python required.',.5)
        self.assertEqual(r['requirements'][0]['state'],'explicitly_contradicted')
    def test_optional_and_traits(self):
        r=score('communication','We expect communication. Python preferred.',.5)
        self.assertIsNone(r['components']['skills']);self.assertEqual(r['score'],.75)
    def test_contributions(self):
        r=score('Python','Candidates should demonstrate Python SQL.',-.2)
        self.assertAlmostEqual(r['score'],sum(r['contributions'].values()))
        self.assertAlmostEqual(r['score'],(.6*.4+.2*.5)/.8)
    def test_experience_qualification_partial(self):
        r=score('3 years Python experience. Bachelor degree.','3 years Python required. 5 years SQL required. Bachelor required. Master required.',.5)
        self.assertEqual(r['components']['experience'],.5);self.assertEqual(r['components']['qualifications'],.5)
        self.assertEqual(r['counts']['skills']['assessable'],0)
