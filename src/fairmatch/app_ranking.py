"""Application routing; frozen research scorers and legacy behavior unchanged."""
from collections import defaultdict
from .pipeline import rank_candidates as legacy_rank
from .hybrid_v3 import score,job_requirements
from .explanations import explain
from .reranking import rerank

def rank_candidates(rows,mode='semantic',mitigation='baseline'):
    if mode!='hybrid_v3':return legacy_rank(rows,mode,mitigation)
    jobs=defaultdict(list);seen=set();prepared={}
    for row in rows:
        key=row['candidate_id'],row['job_id']
        if key in seen:raise ValueError('Duplicate candidate/job pair')
        seen.add(key)
        if row.get('semantic_available') is False:raise ValueError('Semantic scores unavailable; run the model before selecting this mode')
        text=row['job_text']
        if text not in prepared:prepared[text]=job_requirements(text)
        components=score(row['resume_text'],text,float(row['transformer_score']),prepared[text])
        jobs[row['job_id']].append({**row,'ranking_score':components['score'],'hybrid_components':components,'lexical_explanation':explain(row['resume_text'],text),'scorer_version':'hybrid_v3'})
    result=[]
    for job,group in sorted(jobs.items()):
        base=sorted(group,key=lambda r:(-r['ranking_score'],int(r['transformer_rank']),r['candidate_id']))
        source={r['candidate_id']:(i,r) for i,r in enumerate(base,1)}
        adapted=[{**r,'transformer_score':str(r['ranking_score']),'transformer_rank':str(i)} for i,r in enumerate(base,1)]
        ordered,quota=rerank(adapted,'Transformer',mitigation)
        for position,r in enumerate(ordered,1):
            before,original=source[r['candidate_id']]
            result.append({**original,'mode':mode,'mitigation':mitigation,'baseline_rank':before,'rank':position,'positions_gained':before-position,'quota':quota,'rank_reason':'Hybrid v3 evidence-score ordering' if mitigation=='baseline' else 'Experimental group allocation; v3 score unchanged; school group is not qualification'})
    return result
