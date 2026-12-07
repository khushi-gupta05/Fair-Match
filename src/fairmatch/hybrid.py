"""Experimental, untuned scoring from conservative explicit evidence."""
import math
import re
from .explanations import evidence

WEIGHTS={'semantic':.60,'skills':.20,'experience':.15,'qualifications':.05}

def clauses(text):
    return [m for m in re.finditer(r'[^;\n.!?]+',text)]

def structured(text):
    """Extract restricted atomic requirements; complex/negative clauses need review."""
    out=[]
    for m in clauses(text):
        clause=m.group()
        if re.search(r'\b(no|not|without|or|preferred|optional|pursuing|studying|planned|seeking)\b',clause,re.I): continue
        required=bool(re.search(r'\b(required|must|mandatory)\b',clause,re.I))
        skills={x['skill'] for x in evidence(clause) if x['status']=='mentioned'}
        for skill in sorted(skills):
            out.append({'kind':'skill','name':skill,'required':required,'text':clause,'start':m.start(),'end':m.end()})
        years=re.search(r'\b(\d+)\+?\s+years?\s+(?:of\s+)?(?:experience\s+(?:in|with)\s+)?([\w+#-]+)',clause,re.I)
        if years and years.group(2).lower() in skills:
            out.append({'kind':'experience','name':years.group(2).lower(),'years':int(years.group(1)),
                        'required':required,'text':clause,'start':m.start(),'end':m.end()})
        for degree in ('bachelor','master','phd'):
            if re.search(r'\b'+degree+r"(?:'s|s)?\b",clause,re.I):
                out.append({'kind':'qualification','name':degree,'required':required,'text':clause,'start':m.start(),'end':m.end()})
    return out

def score(resume,job,cosine,weights=None):
    weights=dict(WEIGHTS if weights is None else weights)
    if set(weights)!=set(WEIGHTS) or any(not math.isfinite(w) or w<0 for w in weights.values()) or weights['semantic']<=0:
        raise ValueError('Finite nonnegative component weights and positive semantic weight required')
    if not math.isfinite(cosine) or not -1<=cosine<=1: raise ValueError('Invalid cosine')
    r,j=structured(resume),structured(job)
    requirements={(x['kind'],x['name']):x for x in j if x['required']}
    # Years-qualified skills belong only to experience, not also skill coverage.
    for kind,name in list(requirements):
        if kind=='experience': requirements.pop(('skill',name),None)
    states=[]
    for (kind,name),req in sorted(requirements.items()):
        candidates=[x for x in r if x['kind']==kind and x['name']==name]
        # A short mention is not proof of total career duration; only sufficient
        # explicit matching-domain evidence can establish support.
        supported=any(x.get('years',0)>=req.get('years',0) for x in candidates)
        states.append({'requirement':req,'state':'supported' if supported else 'unknown',
                       'resume_evidence':candidates,'component':{'skill':'skills','experience':'experience','qualification':'qualifications'}[kind]})
    values={'semantic':(cosine+1)/2}
    for component in ('skills','experience','qualifications'):
        items=[x for x in states if x['component']==component]
        # Partial evidence is disclosed, not converted into a failure score.
        values[component]=1.0 if items and all(x['state']=='supported' for x in items) else None
    denominator=sum(weights[k] for k,v in values.items() if v is not None)
    contributions={k:weights[k]*v/denominator if v is not None else 0.0 for k,v in values.items()}
    return {'score':sum(contributions.values()),'raw_cosine':cosine,'components':values,
            'weights':weights,'contributions':contributions,'active_weight':denominator,
            'requirements':states,'mandatory_review_needed':any(x['state']=='unknown' for x in states),
            'required_skill_evidence_coverage':(sum(x['state']=='supported' for x in states if x['component']=='skills')/
                sum(x['component']=='skills' for x in states)) if any(x['component']=='skills' for x in states) else None,
            'interpretation':'Evidence-conditioned experimental score, not qualification probability. Unknown components omitted; no mandatory penalty.'}
