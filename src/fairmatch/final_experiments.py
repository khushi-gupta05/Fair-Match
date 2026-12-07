"""Phase 8B: immutable expanded-pool evaluation, cached scores only."""
import csv
import hashlib
import io
import json
import statistics
from collections import defaultdict
from pathlib import Path
from .hybrid import score, WEIGHTS
from .reranking import rerank
from .evaluation import metrics_for_labels, METRICS
from .fairness import group_metrics, binary_gaps

ROOT=Path(__file__).resolve().parents[2]
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def key(r): return r['candidate_id'],r['job_id']
def main():
    base=ROOT/'results/readiness/phase8a'
    manifest=json.loads((base/'manifest.json').read_text())
    for name,h in manifest['inputs_code_sha256'].items():
        if sha(ROOT/name)!=h: raise ValueError(f'Frozen input changed: {name}')
    for name,h in manifest['outputs_sha256'].items():
        if sha(base/name)!=h: raise ValueError(f'Frozen output changed: {name}')
    template=read(base/'blinded_annotation.csv'); completed=read(base/'completed_annotation.csv')
    t={r['annotation_id']:r for r in template}; c={r['annotation_id']:r for r in completed}
    if len(c)!=len(completed) or len(c)!=41 or c.keys()!=t.keys(): raise ValueError('Annotation IDs mismatch')
    for token,r in c.items():
        if any(r[f]!=t[token][f] for f in ('job_text','resume_text')) or r['relevance'] not in ('0','1','2','3'): raise ValueError(f'Invalid annotation {token}')
        r['annotator_id']='gemini_assisted_human_reviewed'
    mapping={r['annotation_id']:r for r in read(base/'PRIVATE_annotation_key.csv')}
    full=read(ROOT/'results/fairmatch_ranked_results.csv'); index={key(r):r for r in full}
    old=read(ROOT/'results/audit/phase1_86c601b9a3b430aa/pooled_evaluation_dataset.csv')
    labels={key(r):int(r['human_relevance']) for r in old}
    merged=[dict(candidate_id=k[0],job_id=k[1],human_relevance=v,provenance='legacy_gemini_assisted_researcher_approved') for k,v in labels.items()]
    for token,r in c.items():
        pair=key(mapping[token])
        if pair in labels or pair not in index: raise ValueError('Annotation pair collision')
        if any(index[pair][f]!=r[f] for f in ('job_text','resume_text')): raise ValueError('Source text mismatch')
        labels[pair]=int(r['relevance']);merged.append(dict(candidate_id=pair[0],job_id=pair[1],human_relevance=int(r['relevance']),provenance=r['annotator_id']))
    if len(labels)!=238: raise ValueError('Expected expanded 238-pair pool')
    out=ROOT/'results/final/phase8b';out.mkdir(parents=True,exist_ok=True)
    def save(name,data):
        path=out/name
        if path.exists() and path.read_bytes()!=data: raise ValueError(f'Refusing overwrite {name}')
        if not path.exists(): path.write_bytes(data)
    def table(name,rows):
        buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(rows[0]) if rows else ['none']);w.writeheader();w.writerows(rows);save(name,buf.getvalue().encode('utf-8-sig'))
    table('validated_annotations.csv',list(c.values()));table('merged_judgments.csv',merged)
    profiles={'hybrid':WEIGHTS,'hybrid_structured_heavier':dict(zip(WEIGHTS,(.4,.3,.225,.075))),'hybrid_semantic_heavier':dict(zip(WEIGHTS,(.8,.1,.075,.025)))}
    cached={(key(r),r['mode']):float(r['ranking_score']) for r in read(base/'rankings.csv') if r['mitigation']=='baseline'}
    scores={};availability=[]
    for r in full:
        features=score(r['resume_text'],r['job_text'],float(r['transformer_score']))
        if abs(features['score']-cached[key(r),'hybrid'])>1e-12: raise ValueError('Hybrid cache parity failure')
        availability.append(dict(candidate_id=r['candidate_id'],job_id=r['job_id'],**features['components']))
        for mode,weights in profiles.items():
            values=features['components'];den=sum(weights[k] for k,v in values.items() if v is not None)
            scores[key(r),mode]=sum(weights[k]*v for k,v in values.items() if v is not None)/den
        for mode in ('lexical','semantic'): scores[key(r),mode]=cached[key(r),mode]
    modes=('lexical','semantic',*profiles);policies=('baseline','equal','proportional')
    ordered={};coverage=[];missing=set();rank_records=[]
    for universe in ('full','pool'):
        jobs=defaultdict(list)
        for r in full:
            if universe=='full' or key(r) in labels: jobs[r['job_id']].append(r)
        for mode in modes:
            for policy in policies:
                for job,rows in sorted(jobs.items()):
                    tie='tfidf_rank' if mode=='lexical' else 'transformer_rank'
                    base_order=sorted(rows,key=lambda r:(-scores[key(r),mode],int(r[tie]),r['candidate_id']))
                    adapted=[{**r,'transformer_score':str(scores[key(r),mode]),'transformer_rank':str(i)} for i,r in enumerate(base_order,1)]
                    ranked,_=rerank(adapted,'Transformer',policy)
                    ordered[universe,mode,policy,job]=ranked
                    for i,r in enumerate(ranked,1): rank_records.append(dict(universe=universe,mode=mode,policy=policy,job_id=job,candidate_id=r['candidate_id'],rank=i,score=scores[key(r),mode]))
                    if universe=='full':
                        for k in (5,10):
                            absent=[r for r in ranked[:k] if key(r) not in labels];missing.update(key(r) for r in absent)
                            coverage.append(dict(mode=mode,policy=policy,job_id=job,k=k,judged=k-len(absent),total=k))
    table('coverage.csv',coverage);table('component_availability.csv',availability);table('rankings.csv',rank_records)
    if missing:
        table('additional_unjudged_pairs.csv',[dict(candidate_id=k[0],job_id=k[1]) for k in sorted(missing)])
        raise ValueError(f'{len(missing)} new unjudged sensitivity pairs: stop and request annotations')
    utility=[];fair=[];groups=[]
    for (universe,mode,policy,job),ranked in ordered.items():
        identity=dict(mode=mode,policy=policy,job_id=job)
        if universe=='pool':
            values,reasons=metrics_for_labels([labels[key(r)] for r in ranked]);utility.append({**identity,**values})
        else:
            for k in (5,10):
                gm=group_metrics(ranked,k);fair.append({**identity,'k':k,**binary_gaps(gm)})
                groups.extend({**identity,**g} for g in gm)
    macro=[]
    for mode in modes:
        for policy in policies:
            rs=[r for r in utility if r['mode']==mode and r['policy']==policy]
            macro.append(dict(mode=mode,policy=policy,**{m:statistics.mean(r[m] for r in rs if r[m] is not None) for m in METRICS}))
    table('utility_per_job.csv',utility);table('utility_macro.csv',macro);table('fairness_per_job.csv',fair);table('group_metrics.csv',groups)
    import numpy as np
    rng=np.random.default_rng(20261206);samples=rng.integers(0,12,size=(10000,12));paired=[]
    for mode in modes:
        base_rows=[r for r in utility if r['mode']==mode and r['policy']=='baseline']
        for policy in ('equal','proportional'):
            other=[r for r in utility if r['mode']==mode and r['policy']==policy]
            for m in METRICS:
                delta=np.array([b[m]-a[m] for a,b in zip(base_rows,other)]);means=delta[samples].mean(axis=1)
                paired.append(dict(mode=mode,policy=policy,metric=m,mean_change=float(delta.mean()),ci_low=float(np.quantile(means,.025)),ci_high=float(np.quantile(means,.975))))
    table('paired_changes.csv',paired)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size':9,'savefig.dpi':300})
    names=[r['mode']+' / '+r['policy'] for r in macro]
    fig,ax=plt.subplots(figsize=(10,6));ax.barh(names,[r['ndcg_at_10'] for r in macro]);ax.set(xlim=(0,1),xlabel='Mean pooled nDCG@10 (238 AI-assisted, human-reviewed judgments)',title='Ranking utility — common expanded judged pool');fig.tight_layout()
    for ext in ('png','svg','pdf'): fig.savefig(out/f'pooled_utility.{ext}')
    plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,6))
    for i,r in enumerate(macro):
        gap=statistics.mean(x['absolute_selection_rate_gap'] for x in fair if x['mode']==r['mode'] and x['policy']==r['policy'] and x['k']==10)
        ax.scatter(gap,r['ndcg_at_10']);ax.annotate(str(i+1),(gap,r['ndcg_at_10']),xytext=(4,i%3*9),textcoords='offset points')
    ax.set(xlabel='Full-population mean absolute group selection-rate gap @10',ylabel='Mean pooled nDCG@10',title='Exploratory trade-offs — different evaluation universes')
    fig.text(.70,.15,'\n'.join(f'{i+1}: {n}' for i,n in enumerate(names)),fontsize=7);fig.subplots_adjust(right=.68)
    for ext in ('png','svg','pdf'): fig.savefig(out/f'tradeoffs.{ext}')
    plt.close(fig)
    inputs=[base/'completed_annotation.csv',base/'manifest.json',Path(__file__),ROOT/'docs/EVALUATION_PROTOCOL.md']
    record=dict(annotation_approval='Owner personally reviewed and approved Gemini-assisted labels, 2026-12-07',annotator_id='gemini_assisted_human_reviewed',judgments=238,weights=profiles,seed=20261206,bootstrap=10000,inputs_sha256={str(p.relative_to(ROOT)):sha(p) for p in inputs},outputs_sha256={p.name:sha(p) for p in out.iterdir() if p.name!='manifest.json'},limitations=['Educational information visible in text; not group-blinded','No independent human ground truth','School group legitimacy unverified','Full fairness and pooled utility are separate universes'])
    save('manifest.json',json.dumps(record,indent=2).encode())
    print(json.dumps(macro,indent=2));print('Completed; 238 judgments; all 15 configurations have full top-10 coverage.')

if __name__=='__main__': main()
