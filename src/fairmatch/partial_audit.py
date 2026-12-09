"""Coverage-only v3 audit; never reads relevance values or evaluates utility."""
import csv,io,json,hashlib
from collections import defaultdict
from .final_experiments import ROOT,read,key,sha
from .hybrid_v3 import score,job_requirements
from .reranking import rerank

def main():
    out=ROOT/'results/diagnostics/phase8b2_partial_v3';out.mkdir(parents=True,exist_ok=True)
    full=read(ROOT/'results/fairmatch_ranked_results.csv')
    # Membership only: label values are not used in any rule, score or diagnostic.
    judged={key(r) for r in read(ROOT/'results/final/phase8b/merged_judgments.csv')}
    jobs=defaultdict(list)
    for r in full:jobs[r['job_id']].append(r)
    records=[];available=[];coverage=[];rankings=[];missing={};definitions={}
    for job,rows in sorted(jobs.items()):
        prepared=job_requirements(rows[0]['job_text']);definitions[job]=prepared;scored=[]
        for r in rows:
            s=score(r['resume_text'],r['job_text'],float(r['transformer_score']),prepared)
            assert 0<=s['score']<=1 and abs(s['score']-sum(s['contributions'].values()))<1e-12
            records.append(dict(candidate_id=r['candidate_id'],job_id=job,**s));scored.append({**r,'v3_score':s['score']})
        local=[r for r in records if r['job_id']==job]
        assert len({r['counts']['skills']['assessable'] for r in local})==1
        available.append(dict(job_id=job,n=len(rows),assessable_skills=local[0]['counts']['skills']['assessable'],unsupported_skills=local[0]['counts']['skills']['unsupported'],**{c:sum(r['components'][c] is not None for r in local) for c in ('skills','experience','qualifications')}))
        base=sorted(scored,key=lambda r:(-r['v3_score'],int(r['transformer_rank']),r['candidate_id']))
        adapted=[{**r,'transformer_score':str(r['v3_score']),'transformer_rank':str(i)} for i,r in enumerate(base,1)]
        for policy in ('baseline','equal','proportional'):
            ranked,_=rerank(adapted,'Transformer',policy)
            rankings.extend(dict(candidate_id=r['candidate_id'],job_id=job,policy=policy,rank=i,score=r['v3_score']) for i,r in enumerate(ranked,1))
            for k in (5,10):
                absent=[r for r in ranked[:k] if key(r) not in judged]
                coverage.append(dict(job_id=job,policy=policy,k=k,judged=k-len(absent),total=k));missing.update({key(r):r for r in absent})
    payloads={'scores.json':json.dumps(records,indent=2).encode(),'job_requirements.json':json.dumps(definitions,indent=2).encode()}
    def table(name,rows,fields=None):
        buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows);payloads[name]=buf.getvalue().encode('utf-8-sig')
    table('availability.csv',available);table('coverage.csv',coverage);table('rankings.csv',rankings)
    annotations=[];mapping=[]
    for i,(pair,r) in enumerate(sorted(missing.items(),key=lambda x:hashlib.sha256('|'.join(x[0]).encode()).hexdigest()),1):
        token=f'P{i:04d}';annotations.append(dict(annotation_id=token,job_text=r['job_text'],resume_text=r['resume_text'],relevance='',annotator_id='',notes=''));mapping.append(dict(annotation_id=token,candidate_id=pair[0],job_id=pair[1]))
    table('blinded_annotation.csv',annotations,['annotation_id','job_text','resume_text','relevance','annotator_id','notes']);table('PRIVATE_annotation_key.csv',mapping,['annotation_id','candidate_id','job_id'])
    inputs=[ROOT/'src/fairmatch/hybrid_v3.py',ROOT/'src/fairmatch/hybrid_v2.py',ROOT/'src/fairmatch/hybrid.py',ROOT/'src/fairmatch/explanations.py',ROOT/'src/fairmatch/partial_audit.py',ROOT/'results/fairmatch_ranked_results.csv',ROOT/'results/final/phase8b/merged_judgments.csv']
    payloads['manifest.json']=json.dumps(dict(inputs_sha256={str(p.relative_to(ROOT)):sha(p) for p in inputs},outputs_sha256={n:hashlib.sha256(b).hexdigest() for n,b in payloads.items()},additional_annotations=len(missing),comparative_evaluation=False),indent=2).encode()
    for name,data in payloads.items():
        p=out/name
        if p.exists() and p.read_bytes()!=data:raise ValueError('Refusing overwrite '+name)
        if not p.exists():p.write_bytes(data)
    print(json.dumps(available));print('Additional annotations:',len(missing))

if __name__=='__main__':main()
