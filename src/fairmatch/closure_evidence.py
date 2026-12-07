"""Phase 8 closure: saved v3 group diagnostics and paired uncertainty only."""
import csv,io,json,statistics
from collections import defaultdict
import numpy as np
from .final_experiments import ROOT,read,key,sha
from .fairness import group_metrics,binary_gaps
from .evaluation import METRICS

def main():
    ranking=ROOT/'results/diagnostics/phase8b2_partial_v3/rankings.csv'
    metrics=ROOT/'results/final/phase8b2_v3_comparison/per_job.csv'
    source=ROOT/'results/fairmatch_ranked_results.csv'
    lookup={key(r):r for r in read(source)};groups=defaultdict(list)
    for r in read(ranking):groups[r['job_id'],r['policy']].append(r)
    fairness=[]
    for (job,policy),rs in sorted(groups.items()):
        ordered=[lookup[key(r)] for r in sorted(rs,key=lambda r:int(r['rank']))]
        assert len(ordered)==80 and len({key(r) for r in ordered})==80
        for k in (5,10):fairness.append(dict(job_id=job,policy=policy,k=k,**binary_gaps(group_metrics(ordered,k))))
    per=read(metrics);rng=np.random.default_rng(20261206);samples=rng.integers(0,12,(10000,12));paired=[]
    for policy in ('baseline','equal','proportional'):
        a=sorted([r for r in per if r['universe']=='pool285' and r['mode']=='hybrid_v3' and r['policy']==policy],key=lambda r:r['job_id'])
        for reference in ('semantic','lexical','v3_baseline'):
            b=sorted([r for r in per if r['universe']=='pool285' and r['mode']==('hybrid_v3' if reference=='v3_baseline' else reference) and r['policy']==('baseline' if reference=='v3_baseline' else policy)],key=lambda r:r['job_id'])
            assert len(a)==len(b)==12
            for metric in METRICS:
                d=np.array([float(x[metric])-float(y[metric]) for x,y in zip(a,b)]);boot=d[samples].mean(axis=1)
                paired.append(dict(policy=policy,reference=reference,metric=metric,mean=float(d.mean()),low=float(np.quantile(boot,.025)),high=float(np.quantile(boot,.975))))
    out=ROOT/'results/final/phase8_closure';out.mkdir(parents=True,exist_ok=True)
    outputs={}
    for name,rows in [('v3_fairness.csv',fairness),('paired_uncertainty.csv',paired)]:
        buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);p=out/name
        data=buf.getvalue().encode('utf-8-sig')
        if p.exists():assert p.read_bytes()==data
        else:p.write_bytes(data)
        outputs[name]=sha(p)
    record=dict(inputs={str(p.relative_to(ROOT)):sha(p) for p in (ranking,metrics,source)},outputs=outputs,seed=20261206,resamples=10000)
    (out/'manifest.json').write_text(json.dumps(record,indent=2))
    for policy in ('baseline','equal','proportional'):print(policy,statistics.mean(r['absolute_selection_rate_gap'] for r in fairness if r['policy']==policy and r['k']==10))
    print('72 group-diagnostic rows; 63 paired metric intervals; 12 jobs each.')

if __name__=='__main__':main()
