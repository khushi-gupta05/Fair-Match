import copy,json,unittest
from fairmatch.final_experiments import ROOT,read,key
from fairmatch.app_ranking import rank_candidates
from fairmatch.pipeline import rank_candidates as legacy

class AdapterTests(unittest.TestCase):
    def test_frozen_parity_all_pairs_policies(self):
        rows=read(ROOT/'results/fairmatch_ranked_results.csv');original=copy.deepcopy(rows)
        saved=json.loads((ROOT/'results/diagnostics/phase8b2_partial_v3/scores.json').read_text())
        expected={key(r):r for r in saved}
        ranks=read(ROOT/'results/diagnostics/phase8b2_partial_v3/rankings.csv')
        for policy in ('baseline','equal','proportional'):
            output=rank_candidates(rows,'hybrid_v3',policy)
            self.assertEqual(len(output),960)
            positions={key(r):int(r['rank']) for r in ranks if r['policy']==policy}
            for r in output:
                self.assertAlmostEqual(r['ranking_score'],expected[key(r)]['score'],places=12)
                self.assertEqual(r['hybrid_components']['components'],expected[key(r)]['components'])
                self.assertEqual(r['rank'],positions[key(r)])
                self.assertAlmostEqual(sum(r['hybrid_components']['contributions'].values()),r['ranking_score'])
                self.assertEqual(r['transformer_score'],original[rows.index(next(x for x in rows if key(x)==key(r)))]['transformer_score'])
            decoded=json.loads(json.dumps(output))
            self.assertTrue(all(r['mode']=='hybrid_v3' and r['mitigation']==policy for r in decoded))
        self.assertEqual(rows,original)
    def test_legacy_exact_parity(self):
        rows=read(ROOT/'results/fairmatch_ranked_results.csv')[:3]
        for mode in ('lexical','semantic','hybrid'):
            self.assertEqual(rank_candidates(rows,mode),legacy(rows,mode))
    def test_guards(self):
        row=read(ROOT/'results/fairmatch_ranked_results.csv')[0]
        with self.assertRaisesRegex(ValueError,'Duplicate'):rank_candidates([row,row],'hybrid_v3')
        with self.assertRaisesRegex(ValueError,'unavailable'):rank_candidates([{**row,'semantic_available':False}],'hybrid_v3')
