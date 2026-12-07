"""Frozen-score v3 evaluation and bulk-approval sensitivity; no inference/tuning."""
import json,io,csv,math,statistics
from collections import defaultdict
from .final_experiments import ROOT,read,key,sha
from .evaluation import metrics_for_labels,METRICS
from .reranking import rerank

def main():
    directories=['results/evaluation_pools/expanded_285_v2','results/diagnostics/phase8b2_partial_v3','results/final/phase8b']
    frozen={}
    for directory in directories:
        path=ROOT/directory;manifest=json.loads((path/'manifest.json').read_text(encoding='utf-8-sig'))
        for section,base in [('inputs_sha256',ROOT),('outputs_sha256',path)]:
            for name,digest in manifest.get(section,{}).items():
                p=base/name
                assert sha(p)==digest, str(p)
                frozen[str(p.relative_to(ROOT))]=digest
    rows=read(ROOT/'results/fairmatch_ranked_results.csv')
    pool=read(ROOT/'results/evaluation_pools/expanded_285_v2/judgments.csv')
    old=read(ROOT/'results/final/phase8b/merged_judgments.csv')
    sets={'pool285':pool,'without_bulk254':[r for r in pool if r['approval_type']!='bulk_owner_approval'],'legacy238':old}
    assert [len(x) for x in sets.values()]==[285,254,238]
    scores={key(r):r['score'] for r in json.loads((ROOT/'results/diagnostics/phase8b2_partial_v3/scores.json').read_text())}
    per=[];ranks=[];coverage=[];orders={}
    for universe,judgments in sets.items():
        labels={key(r):int(r['human_relevance']) for r in judgments};jobs=defaultdict(list)
        for r in rows:jobs[r['job_id']].append(r)
        for mode in ('lexical','semantic','hybrid_v1','hybrid_v3'):
            for job,full in sorted(jobs.items()):
                value=lambda r:float(r['tfidf_score']) if mode=='lexical' else scores[key(r)] if mode=='hybrid_v3' else (float(r['transformer_score'])+1)/2 if mode=='hybrid_v1' else float(r['transformer_score'])
                tie='tfidf_rank' if mode=='lexical' else 'transformer_rank'
                for scope,candidates in [('full',full),('judged',[r for r in full if key(r) in labels])]:
                    base=sorted(candidates,key=lambda r:(-value(r),int(r[tie]),r['candidate_id']))
                    adapted=[{**r,'transformer_score':str(value(r)),'transformer_rank':str(i)} for i,r in enumerate(base,1)]
                    for policy in ('baseline','equal','proportional'):
                        ordered,_=rerank(adapted,'Transformer',policy)
                        again,_=rerank(list(reversed(adapted)),'Transformer',policy)
                        assert [key(r) for r in ordered]==[key(r) for r in again]
                        ident=dict(universe=universe,mode=mode,policy=policy,job_id=job)
                        if scope=='full':
                            for k in (5,10):coverage.append({**ident,'k':k,'judged':sum(key(r) in labels for r in ordered[:k]),'total':k})
                            continue
                        ls=[labels[key(r)] for r in ordered];v,reasons=metrics_for_labels(ls)
                        assert len(ls)>=10 and sum(x>=2 for x in ls)>0
                        for k in (5,10):
                            hits=sum(x>=2 for x in ls[:k]);dcg=lambda a:sum((2**x-1)/math.log2(i+2) for i,x in enumerate(a[:k]))
                            assert abs(v[f'precision_at_{k}']-hits/k)<1e-12
                            assert abs(v[f'pooled_recall_at_{k}']-hits/sum(x>=2 for x in ls))<1e-12
                            assert abs(v[f'ndcg_at_{k}']-dcg(ls)/dcg(sorted(ls,reverse=True)))<1e-12
                        assert v['reciprocal_rank']==next((1/i for i,x in enumerate(ls,1) if x>=2),0)
                        per.append({**ident,**v});orders[universe,mode,policy,job]=[key(r) for r in ordered]
                        ranks.extend({**ident,'candidate_id':r['candidate_id'],'rank':i,'label':labels[key(r)]} for i,r in enumerate(ordered,1))
    macro=[]
    for universe in sets:
        for mode in ('lexical','semantic','hybrid_v1','hybrid_v3'):
            for policy in ('baseline','equal','proportional'):
                rs=[r for r in per if (r['universe'],r['mode'],r['policy'])==(universe,mode,policy)]
                macro.append(dict(universe=universe,mode=mode,policy=policy,eligible_jobs=len(rs),**{m:statistics.mean(r[m] for r in rs) for m in METRICS}))
    historical=read(ROOT/'results/final/phase8b/utility_per_job.csv')
    for r in per:
        if r['universe']=='legacy238' and r['mode'] in ('lexical','semantic','hybrid_v1'):
            h=next(x for x in historical if x['job_id']==r['job_id'] and x['policy']==r['policy'] and x['mode']==('hybrid' if r['mode']=='hybrid_v1' else r['mode']))
            assert all(abs(float(h[m])-r[m])<1e-12 for m in METRICS)
    diffs=[];movements=[]
    lookup={(r['universe'],r['mode'],r['policy'],r['job_id']):r for r in per}
    for r in per:
        u,m,p,j=r['universe'],r['mode'],r['policy'],r['job_id']
        comparisons=[]
        if m=='hybrid_v3':comparisons.append(('logic_v3_minus_v1',lookup[u,'hybrid_v1',p,j]))
        if u=='pool285':comparisons.extend([('pool285_minus_238',lookup['legacy238',m,p,j]),('pool285_minus_254',lookup['without_bulk254',m,p,j])])
        for contrast,b in comparisons:diffs.append(dict(contrast=contrast,universe=u,mode=m,policy=p,job_id=j,**{metric:r[metric]-b[metric] for metric in METRICS}))
        if m=='hybrid_v3':
            before={k:i for i,k in enumerate(orders[u,'hybrid_v1',p,j],1)}
            movements.extend(dict(universe=u,policy=p,job_id=j,candidate_id=k[0],v1_rank=before[k],v3_rank=i,positions_gained=before[k]-i) for i,k in enumerate(orders[u,m,p,j],1))
    out=ROOT/'results/final/phase8b2_v3_comparison';out.mkdir(parents=True,exist_ok=True)
    payloads={}
    for name,table in [('per_job.csv',per),('aggregate.csv',macro),('rankings.csv',ranks),('coverage.csv',coverage),('metric_differences.csv',diffs),('ranking_changes.csv',movements)]:
        b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=list(table[0]));w.writeheader();w.writerows(table);payloads[name]=b.getvalue().encode('utf-8-sig')
    lines=['# Common-pool comparative results','', '| Pool | Method | Policy | P5 | P10 | R5 pooled | R10 pooled | MRR | nDCG5 | nDCG10 |','|---|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for r in macro:lines.append('| '+' | '.join([r['universe'],r['mode'],r['policy'],*[f'{r[m]:.6f}' for m in METRICS]])+' |')
    payloads['RESULTS.md']='\n'.join(lines).encode()
    import hashlib
    frozen[str(__file__ and __import__('pathlib').Path(__file__).relative_to(ROOT))]=sha(__import__('pathlib').Path(__file__))
    payloads['manifest.json']=json.dumps(dict(inputs_sha256=frozen,outputs_sha256={n:hashlib.sha256(b).hexdigest() for n,b in payloads.items()},independent_metric_checks=len(per),deterministic_permutation_checks=True,historical_parity=True),indent=2).encode()
    for name,data in payloads.items():
        p=out/name
        if p.exists():assert p.read_bytes()==data,'Determinism/output mismatch '+name
        else:p.write_bytes(data)
    for name,h in frozen.items():assert sha(ROOT/name)==h
    print(json.dumps([r for r in macro if r['universe']=='pool285'],indent=2));print('Verified',len(per),'per-job metric vectors; historical parity and frozen hashes passed.')

if __name__=='__main__':main()
