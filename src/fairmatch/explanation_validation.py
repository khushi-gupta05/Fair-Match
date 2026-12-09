"""Reproducible Phase 4 evidence export and saved-rank validation; no ranking runs."""
import hashlib
import json
import sys
from pathlib import Path
if not __package__:
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fairmatch.data_validation import read_csv,sha256
from fairmatch.explanations import explain,rank_change

def main():
    root=Path(__file__).resolve().parents[2]
    run=root/'results/fairness/phase3_cd1ea83243a73979'
    manifest=json.loads((run/'manifest.json').read_text())
    for section,base in [('inputs_sha256',root),('outputs_sha256',run),('code_sha256',root)]:
        for name,digest in manifest[section].items():
            if sha256(base/name)!=digest: raise ValueError('Frozen file changed: '+name)
    paths=['data/pairs_longtext.csv','results/fairness/phase3_cd1ea83243a73979/rankings.csv',
           'src/fairmatch/explanations.py','src/fairmatch/explanation_validation.py']
    hashes={p:sha256(root/p) for p in paths}
    records=[]; review=[]; seen=set()
    for r in read_csv(root/paths[0]).rows:
        result={'candidate_id':r['candidate_id'],'job_id':r['job_id'],**explain(r['resume_text'],r['job_text'])}
        records.append(result)
        if r['job_id'] not in seen:
            seen.add(r['job_id'])
            review.append({**result,'resume_text':r['resume_text'],'job_text':r['job_text'],
                'reviewer':'AI-assisted source-text review; not independent human validation',
                'human_review':'pending: ambiguous terms, requirement scope, proficiency and relevance of experience'})
    rows=read_csv(root/paths[1]).rows
    baseline={(r['universe'],r['model'],r['candidate_id'],r['job_id']):r for r in rows if r['policy']=='baseline'}
    changes=[]
    for r in rows:
        if r['policy'] not in ('equal','proportional'): continue
        b=baseline[r['universe'],r['model'],r['candidate_id'],r['job_id']]
        if b['score']!=r['score']: raise ValueError('Score changed')
        changes.append({k:r[k] for k in ('universe','model','candidate_id','job_id','score')} |
                       rank_change(int(b['rank']),int(r['rank']),r['policy']))
    payloads={name:''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in data).encode('utf-8')
              for name,data in [('explanations.jsonl',records),('review_12_jobs.jsonl',review),('rank_changes.jsonl',changes)]}
    identity=json.dumps(hashes,sort_keys=True).encode()
    out=root/'results/explanations'/('phase4_'+hashlib.sha256(identity).hexdigest()[:16])
    info={'inputs_sha256':hashes,'outputs_sha256':{n:hashlib.sha256(b).hexdigest() for n,b in payloads.items()},
          'pairs':len(records),'review_jobs':len(review),'rank_changes_checked':len(changes),
          'independent_human_validation':False}
    payloads['manifest.json']=json.dumps(info,indent=2).encode()
    assert all(sha256(root/p)==h for p,h in hashes.items())
    out.mkdir(parents=True,exist_ok=True)
    for n,b in payloads.items():
        p=out/n
        if p.exists():
            if p.read_bytes()!=b: raise ValueError('Refusing overwrite: '+str(p))
        else: p.write_bytes(b)
    print(out); print(json.dumps(info,indent=2))

if __name__=='__main__': main()
