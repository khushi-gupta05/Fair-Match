"""Read-only frozen-result diagnostics; no inference or score changes."""
import json, math, statistics
from collections import defaultdict
from .final_experiments import ROOT,read,key
from .hybrid import structured

def main():
    full=read(ROOT/'results/fairmatch_ranked_results.csv')
    features=read(ROOT/'results/final/phase8b/component_availability.csv')
    jobs=defaultdict(list)
    for r in full: jobs[r['job_id']].append(r)
    from tokenizers import Tokenizer
    tok=Tokenizer.from_file(str(ROOT/'models/all-MiniLM-L6-v2/tokenizer.json'));tok.no_truncation()
    result={'jobs':[]}
    for job,rows in sorted(jobs.items()):
        parsed=structured(rows[0]['job_text'])
        result['jobs'].append(dict(job=job,n=len(rows),extracted_skills=sum(x['kind']=='skill' for x in parsed),required_items=sum(x['required'] for x in parsed),experience_items=sum(x['kind']=='experience' for x in parsed),qualification_items=sum(x['kind']=='qualification' for x in parsed),job_tokens=len(tok.encode(rows[0]['job_text']).ids),**{f'{c}_available':sum(r[c]!='' for r in features if r['job_id']==job) for c in ('skills','experience','qualifications')}))
    lengths=[len(tok.encode(r['resume_text']).ids) for r in full]
    result['resume_tokens']={'min':min(lengths),'max':max(lengths),'over256':sum(n>256 for n in lengths),'over512':sum(n>512 for n in lengths)}
    labels={key(r):int(r['human_relevance']) for r in read(ROOT/'results/final/phase8b/merged_judgments.csv')}
    saved=read(ROOT/'results/final/phase8b/rankings.csv');values=[]
    for job,rows in sorted(jobs.items()):
        expected=sorted([r for r in rows if key(r) in labels],key=lambda r:(-float(r['tfidf_score']),int(r['tfidf_rank']),r['candidate_id']))
        actual=sorted([r for r in saved if r['universe']=='pool' and r['mode']=='lexical' and r['policy']=='baseline' and r['job_id']==job],key=lambda r:int(r['rank']))
        assert [key(r) for r in expected]==[key(r) for r in actual]
        ls=[labels[key(r)] for r in expected]
        dcg=lambda a:sum((2**v-1)/math.log2(i+2) for i,v in enumerate(a[:10]))
        values.append(dcg(ls)/dcg(sorted(ls,reverse=True)))
    result['independent_lexical_ndcg10']=statistics.mean(values)
    result['lexical_saved_order_verified']=True
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
