import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from fairmatch.explanations import explain,evidence,rank_change
from fairmatch.data_validation import read_csv

class CompletionTests(unittest.TestCase):
    def test_postgres_alias(self):
        self.assertEqual(explain('Postgres','PostgreSQL')['matched_mentions'],['postgresql'])
    def test_compound_not_generic_react(self):
        self.assertEqual([r['skill'] for r in evidence('react-native')],['react-native'])
    def test_data_vocabulary(self):
        self.assertEqual(explain('hive dbt trino elt','hive dbt trino elt')['mention_coverage'],1)
    def test_ambiguous_metrics_not_qualification(self):
        self.assertEqual(explain('success metrics','metrics')['matched_mentions'],[])
    def test_negation_sentence_boundary(self):
        result=explain('No Java experience. Python projects.','Python')
        self.assertEqual(result['matched_mentions'],['python'])
    def test_optional_plus(self):
        self.assertEqual(evidence('Python is considered a plus')[0]['requirement'],'optional')
    def test_actual_phase3_integration(self):
        rows=read_csv(ROOT/'results/fairness/phase3_cd1ea83243a73979/rankings.csv').rows
        base={(r['universe'],r['model'],r['job_id'],r['candidate_id']):r for r in rows if r['policy']=='baseline'}
        count=0
        for r in rows:
            if r['policy'] not in ('equal','proportional'): continue
            b=base[r['universe'],r['model'],r['job_id'],r['candidate_id']]
            before=dict(r)
            result=rank_change(int(b['rank']),int(r['rank']),r['policy'])
            self.assertEqual(result['positions_gained'],int(b['rank'])-int(r['rank']))
            self.assertEqual(b['score'],r['score'])
            self.assertEqual(r,before)
            count+=1
        self.assertEqual(count,4628)
