"""Phase 8A coverage only; no relevance metrics or new labels."""
import csv
import hashlib
import io
import json
from collections import defaultdict
from pathlib import Path
from .pipeline import rank_candidates
from .hybrid import WEIGHTS

def main():
    root = Path(__file__).resolve().parents[2]
    source = root/'results/fairmatch_ranked_results.csv'
    pool = root/'results/audit/phase1_86c601b9a3b430aa/pooled_evaluation_dataset.csv'
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    frozen = json.loads((root/'results/fairness/phase3_cd1ea83243a73979/manifest.json').read_text())
    assert digest(source) == frozen['inputs_sha256']['results/fairmatch_ranked_results.csv']
    def read(p):
        with p.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
    rows, judged = read(source), read(pool)
    key = lambda r: (r['candidate_id'], r['job_id'])
    lookup = {key(r): r for r in rows}
    labels = {key(r) for r in judged}
    assert len(lookup) == len(rows) == 960 and len(labels) == len(judged) == 197
    assert labels <= lookup.keys()
    coverage, rankings, needed = [], [], defaultdict(list)
    for mode in ('lexical', 'semantic', 'hybrid'):
        for policy in ('baseline', 'equal', 'proportional'):
            ranked = rank_candidates(rows, mode, policy)
            jobs = defaultdict(list)
            for r in ranked:
                jobs[r['job_id']].append(r)
                rankings.append({k:r[k] for k in ('candidate_id','job_id','mode','mitigation','rank','baseline_rank','ranking_score')})
            assert len(jobs) == 12 and all(len(v)==80 for v in jobs.values())
            for job, group in jobs.items():
                assert sorted(r['rank'] for r in group)==list(range(1,81))
                for k in (5,10):
                    top = [r for r in group if r['rank']<=k]
                    count = sum(key(r) in labels for r in top)
                    coverage.append(dict(mode=mode,policy=policy,job_id=job,k=k,judged=count,total=k,unjudged=k-count))
                    for r in top:
                        if key(r) not in labels: needed[key(r)].append(f'{mode}/{policy}/K{k}')
    annotation, mapping = [], []
    for i, pair in enumerate(sorted(needed, key=lambda p:hashlib.sha256('|'.join(p).encode()).hexdigest()),1):
        r=lookup[pair]; token=f'A{i:04d}'
        annotation.append(dict(annotation_id=token,job_text=r['job_text'],resume_text=r['resume_text'],relevance='',annotator_id='',notes=''))
        mapping.append(dict(annotation_id=token,candidate_id=pair[0],job_id=pair[1],introduced_by=';'.join(needed[pair])))
    assert len(annotation)==len(needed) and all(not r['relevance'] for r in annotation)
    out=root/'results/readiness/phase8a'
    out.mkdir(parents=True,exist_ok=True)
    def save(name, data):
        p=out/name
        if p.exists(): assert p.read_bytes()==data, f'Refusing overwrite: {p}'
        else: p.write_bytes(data)
    for name, table in [('coverage.csv',coverage),('rankings.csv',rankings),('blinded_annotation.csv',annotation),('PRIVATE_annotation_key.csv',mapping)]:
        buf=io.StringIO(newline=''); writer=csv.DictWriter(buf,fieldnames=list(table[0]) if table else ['annotation_id']);writer.writeheader();writer.writerows(table)
        save(name,buf.getvalue().encode('utf-8-sig'))
    files=[source,pool,*sorted((root/'src/fairmatch').glob('*.py')),root/'docs/local_model_manifest.json',root/'requirements.txt',root/'app/requirements.txt']
    manifest=dict(primary_weights=WEIGHTS,inputs_code_sha256={str(p.relative_to(root)):digest(p) for p in files},outputs_sha256={p.name:digest(p) for p in out.glob('*.csv')},new_annotations=len(needed),final_evaluation=False)
    save('manifest.json',json.dumps(manifest,indent=2,sort_keys=True).encode())
    for mode in ('lexical','semantic','hybrid'):
        for policy in ('baseline','equal','proportional'):
            print(mode,policy,[(k,sum(r['judged'] for r in coverage if r['mode']==mode and r['policy']==policy and r['k']==k),12*k) for k in (5,10)])
    print('Additional unique annotations:',len(needed))

if __name__=='__main__': main()
