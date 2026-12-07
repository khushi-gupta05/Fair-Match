import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
from fairmatch.explanations import explain, evidence, rank_change

class ExplanationTests(unittest.TestCase):
    def test_alias_and_mobile(self):
        self.assertEqual(explain('Kotlin and natural language processing', 'Kotlin, NLP')['matched_mentions'], ['kotlin','nlp'])
    def test_boundaries(self):
        self.assertEqual(evidence('JavaScript is not Java-like proof of Java proficiency')[0]['skill'], 'javascript')
        self.assertEqual(evidence('pythonic javabeans'), [])
    def test_unknown_not_zero(self):
        self.assertIsNone(explain('Python', 'An excellent collaborator')['mention_coverage'])
        self.assertEqual(explain('Java', 'Python')['mention_coverage'], 0)
    def test_negation_conservative(self):
        result=explain('No Python experience', 'Python required')
        self.assertEqual(result['matched_mentions'], [])
        self.assertEqual(result['resume_evidence'][0]['status'], 'uncertain_negation')
    def test_optional(self):
        self.assertEqual(evidence('Python preferred')[0]['requirement'], 'optional')
        self.assertEqual(evidence('Python')[0]['requirement'], 'unspecified')
    def test_compounds(self):
        self.assertEqual([r['skill'] for r in evidence('REST API')], ['rest api'])
    def test_spans(self):
        text='Build with C++, sklearn and Node.js'
        for r in evidence(text): self.assertEqual(text[r['start']:r['end']],r['text'])
    def test_experience_not_inferred(self):
        result=explain('3 years Python; 2020-2023 engineer', '5 years required')
        self.assertEqual(result['experience_compatibility'],'not_determined')
        self.assertEqual(result['resume_experience_mentions'][0]['text'],'3 years')
    def test_reranking_separate(self):
        self.assertEqual(rank_change(12,8,'equal')['positions_gained'],4)
    def test_invalid(self):
        with self.assertRaises(ValueError): evidence(None)
        with self.assertRaises(ValueError): rank_change(0,1,'equal')
    def test_actual_dataset_evidence_integrity(self):
        from fairmatch.data_validation import read_csv
        root=Path(__file__).resolve().parents[1]
        rows=read_csv(root/'data/pairs_longtext.csv').rows
        self.assertEqual(len(rows),960)
        for row in rows:
            result=explain(row['resume_text'],row['job_text'])
            for kind in ('resume','job'):
                for span in result[kind+'_evidence']:
                    self.assertEqual(row[kind+'_text'][span['start']:span['end']],span['text'])
