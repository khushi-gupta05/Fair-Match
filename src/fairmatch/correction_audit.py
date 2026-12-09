"""Versioned correction coverage and diagnostics, not corrected utility evaluation."""
import csv,io,json,hashlib,statistics
from collections import defaultdict
from .final_experiments import ROOT,read,key,sha
from .hybrid_v2 import requirements,score
from .explanations import evidence
from .reranking import rerank

def main():
    out=ROOT/'results/diagnostics/phase8b2';out.mkdir(parents=True,exist_ok=True)
    full=read(ROOT/'results/fairmatch_ranked_results.csv');old=read(ROOT/'results/final/phase8b/component_availability.csv')
    labels={key(r) for r in read(ROOT/'results/final/phase8b/merged_judgments.csv')}
    jobs=defaultdict(list)
    for r in full:jobs[r['job_id']].append(r)
    review=[];scores=[];availability=[];coverage=[];rankings=[];missing={};diagnostics=[]
    for job,rows in sorted(jobs.items()):
        req=requirements(rows[0]['job_text']);expected={x['name'] for x in req if x['kind']=='skill' and x['level']=='expected'}
        assert expected and not any(x['level']=='mandatory' for x in req)
        review.extend(dict(job_id=job,**x) for x in req)
        current=[]
        for r in rows:
            s=score(r['resume_text'],r['job_text'],float(r['transformer_score']))
            assert abs(s['score']-sum(s['contributions'].values()))<1e-12 and 0<=s['score']<=1
            current.append({**r,'v2_score':s['score']});scores.append(dict(candidate_id=r['candidate_id'],job_id=job,**s))
        availability.append(dict(job_id=job,n=80,expected_skills=len(expected),**{c+'_before':sum(x[c]!='' for x in old if x['job_id']==job) for c in ('skills','experience','qualifications')},**{c+'_after':sum(x['components'][c] is not None for x in scores if x['job_id']==job) for c in ('skills','experience','qualifications')}))
        base=sorted(current,key=lambda r:(-r['v2_score'],int(r['transformer_rank']),r['candidate_id']))
        adapted=[{**r,'transformer_score':str(r['v2_score']),'transformer_rank':str(i)} for i,r in enumerate(base,1)]
        for policy in ('baseline','equal','proportional'):
            ranked,_=rerank(adapted,'Transformer',policy)
            rankings.extend(dict(job_id=job,candidate_id=r['candidate_id'],policy=policy,rank=i,score=r['v2_score']) for i,r in enumerate(ranked,1))
            for k in (5,10):
                absent=[r for r in ranked[:k] if key(r) not in labels]
                coverage.append(dict(job_id=job,policy=policy,k=k,judged=k-len(absent),total=k))
                missing.update({key(r):r for r in absent})
        lex=sorted(rows,key=lambda r:int(r['tfidf_rank']))[:10];sem=sorted(rows,key=lambda r:int(r['transformer_rank']))[:10]
        cov=lambda rs:statistics.mean(len(expected & {e['skill'] for e in evidence(r['resume_text']) if e['status']=='mentioned'})/len(expected) for r in rs)
        diagnostics.append(dict(job_id=job,expected_skills=';'.join(sorted(expected)),top10_overlap=len({key(r) for r in lex}&{key(r) for r in sem}),lexical_skill_coverage=cov(lex),semantic_skill_coverage=cov(sem)))
    def write(name,rows):
        fields=list(dict.fromkeys(k for r in rows for k in r)) if rows else ['annotation_id','job_text','resume_text','relevance','annotator_id','notes']
        b=io.StringIO(newline='');w=csv.DictWriter(b,fieldnames=fields);w.writeheader();w.writerows(rows);p=out/name
        if p.exists() and p.read_text(encoding='utf-8-sig')!=b.getvalue().replace('\r\n','\n'):raise ValueError('Existing output differs')
        if not p.exists():p.write_bytes(b.getvalue().encode('utf-8-sig'))
    for name,data in [('requirements_review.csv',review),('availability.csv',availability),('coverage.csv',coverage),('rankings.csv',rankings),('lexical_semantic_diagnostics.csv',diagnostics)]:write(name,data)
    annotation=[];mapping=[]
    for i,(pair,r) in enumerate(sorted(missing.items(),key=lambda x:hashlib.sha256('|'.join(x[0]).encode()).hexdigest()),1):
        token=f'B{i:04d}';annotation.append(dict(annotation_id=token,job_text=r['job_text'],resume_text=r['resume_text'],relevance='',annotator_id='',notes=''));mapping.append(dict(annotation_id=token,candidate_id=pair[0],job_id=pair[1]))
    write('blinded_annotation.csv',annotation);write('PRIVATE_annotation_key.csv',mapping)
    (out/'score_components.json').write_text(json.dumps(scores,indent=2),encoding='utf-8')
    from .model_loader import load_model
    model=load_model();limit=model.max_seq_length
    lengths=[len(model.tokenizer(r['resume_text'],truncation=False)['input_ids']) for r in full]
    info=dict(actual_local_max_seq_length=limit,tokenizer_model_max_length=model.tokenizer.model_max_length,truncation_side=model.tokenizer.truncation_side,resumes_over_limit=sum(n>limit for n in lengths),max_resume_tokens=max(lengths),additional_annotations=len(missing),skills_available=sum(r['skills_after'] for r in availability),qualifications_available=sum(r['qualifications_after'] for r in availability),experience_available=sum(r['experience_after'] for r in availability))
    (out/'summary.json').write_text(json.dumps(info,indent=2))
    (out/'manifest.json').write_text(json.dumps({str(p.relative_to(ROOT)):sha(p) for p in [ROOT/'src/fairmatch/hybrid_v2.py',ROOT/'src/fairmatch/correction_audit.py',ROOT/'results/fairmatch_ranked_results.csv',ROOT/'results/final/phase8b/manifest.json']},indent=2))
    print(json.dumps(info));print(json.dumps(availability));print(json.dumps(diagnostics))

if __name__=='__main__':main()
