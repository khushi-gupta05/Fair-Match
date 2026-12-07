"""Cached-score pipeline; does not infer embeddings or run final experiments."""
from collections import defaultdict
from .hybrid import score
from .explanations import explain
from .reranking import rerank

def rank_candidates(rows,mode='semantic',mitigation='baseline'):
    if mode not in ('lexical','semantic','hybrid'): raise ValueError('Unknown ranking mode')
    seen=set(); jobs=defaultdict(list)
    for row in rows:
        if mode!='lexical' and row.get('semantic_available') is False:
            raise ValueError('Semantic scores unavailable; run the model before selecting this mode')
        key=row['candidate_id'],row['job_id']
        if key in seen: raise ValueError('Duplicate candidate/job pair')
        seen.add(key)
        hybrid=score(row['resume_text'],row['job_text'],float(row['transformer_score']))
        value=float(row['tfidf_score']) if mode=='lexical' else float(row['transformer_score']) if mode=='semantic' else hybrid['score']
        jobs[row['job_id']].append({**row,'ranking_score':value,'hybrid_components':hybrid,
                                  'lexical_explanation':explain(row['resume_text'],row['job_text'])})
    output=[]
    for job,group in sorted(jobs.items()):
        tie='tfidf_rank' if mode=='lexical' else 'transformer_rank'
        baseline=sorted(group,key=lambda r:(-r['ranking_score'],int(r[tie]),r['candidate_id']))
        # Adapt only temporary copies to the validated reranker; original scores retained.
        adapter=[{**r,'transformer_score':str(r['ranking_score']),'transformer_rank':str(i)} for i,r in enumerate(baseline,1)]
        ranked,quota=rerank(adapter,'Transformer',mitigation)
        original={r['candidate_id']:(i,r) for i,r in enumerate(baseline,1)}
        for position,r in enumerate(ranked,1):
            before,source=original[r['candidate_id']]
            output.append({**source,'mode':mode,'mitigation':mitigation,'baseline_rank':before,'rank':position,
                           'positions_gained':before-position,'quota':quota,
                           'rank_reason':'Relevance score ordering' if mitigation=='baseline' else
                           'Experimental group allocation; ranking score unchanged; school group is not qualification'})
    return output


def main():
    import argparse,json,hashlib
    from pathlib import Path
    from .data_validation import read_csv,sha256
    root=Path(__file__).resolve().parents[2]
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=['lexical','semantic','hybrid'],default='semantic')
    parser.add_argument('--mitigation',choices=['baseline','equal','proportional'],default='baseline')
    args=parser.parse_args()
    source=root/'results/fairmatch_ranked_results.csv'
    digest=sha256(source)
    frozen=json.loads((root/'results/fairness/phase3_cd1ea83243a73979/manifest.json').read_text())
    if digest!=frozen['inputs_sha256']['results/fairmatch_ranked_results.csv']:
        raise ValueError('Cached predictions changed; revalidate before scoring')
    result=rank_candidates(read_csv(source).rows,args.mode,args.mitigation)
    payload=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in result).encode('utf-8')
    manifest={'input_sha256':digest,'mode':args.mode,'mitigation':args.mitigation,
              'code_sha256':{name:sha256(Path(__file__).with_name(name)) for name in
                             ('pipeline.py','hybrid.py','explanations.py','reranking.py','evaluation.py')},
              'output_sha256':hashlib.sha256(payload).hexdigest(),'comparative_evaluation':False}
    identity=hashlib.sha256(json.dumps(manifest,sort_keys=True).encode()).hexdigest()[:16]
    out=root/'results/pipeline'/('phase5_'+identity)
    if sha256(source)!=digest: raise ValueError('Input changed during scoring')
    out.mkdir(parents=True,exist_ok=True)
    for name,data in [('rankings.jsonl',payload),('manifest.json',json.dumps(manifest,indent=2).encode())]:
        p=out/name
        if p.exists():
            if p.read_bytes()!=data: raise ValueError('Refusing changed existing output')
        else: p.write_bytes(data)
    print(out)

if __name__=='__main__': main()
