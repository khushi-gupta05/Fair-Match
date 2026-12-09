"""Partial positive-evidence coverage, never a competence probability."""
import math
import re
from .hybrid import WEIGHTS, structured
from .hybrid_v2 import requirements
from .explanations import evidence, SKILLS

# Trait mentions cannot substantiate assessed interpersonal ability. Fixed for every job/candidate.
UNSUPPORTED_SKILLS=frozenset({'communication','leadership'})

def job_requirements(text):
    found={}
    priority={'unknown':0,'optional':1,'expected':2,'mandatory':3}
    for r in requirements(text):
        k=r['kind'],r['name']
        if k not in found or priority[r['level']]>priority[found[k]['level']]:found[k]=r
    for kind,name in list(found):
        if kind=='experience' and found[kind,name]['level'] in ('expected','mandatory'):found.pop(('skill',name),None)
    return [{**r,'assessable':r['level'] in ('mandatory','expected') and not (r['kind']=='skill' and r['name'] in UNSUPPORTED_SKILLS)} for _,r in sorted(found.items())]

def score(resume,job,cosine,prepared=None):
    if not math.isfinite(cosine) or not -1<=cosine<=1:raise ValueError('Invalid cosine')
    reqs=job_requirements(job) if prepared is None else prepared
    spans=evidence(resume);other=structured(resume);states=[]
    for r in reqs:
        matched=False;contradicted=False;ev=[]
        if r['kind']=='skill':
            ev=[e for e in spans if e['skill']==r['name']]
            matched=any(e['status']=='mentioned' for e in ev)
            # Deliberately narrow explicit denials; clause-level negation alone is insufficient.
            for alias in SKILLS[r['name']]:
                pattern=r'\b(?:no experience (?:in|with)|not proficient in|do not know)\s+'+re.escape(alias)+r'(?![\w+])'
                contradicted=contradicted or bool(re.search(pattern,resume,re.I))
        else:
            ev=[x for x in other if x['kind']==r['kind'] and x['name']==r['name']]
            matched=any(x.get('years',0)>=r.get('years',0) for x in ev)
        state='unsupported' if not r['assessable'] else 'not_evidenced' if matched and contradicted else 'explicitly_contradicted' if contradicted else 'matched' if matched else 'not_evidenced'
        states.append(dict(requirement=r,state=state,evidence=ev,conflicting_evidence=matched and contradicted))
    values={'semantic':(cosine+1)/2};counts={}
    for kind,c in [('skill','skills'),('experience','experience'),('qualification','qualifications')]:
        group=[s for s in states if s['requirement']['kind']==kind and s['requirement']['assessable']]
        n=len(group);m=sum(s['state']=='matched' for s in group)
        values[c]=m/n if n else None
        counts[c]={'assessable':n,'matched':m,'not_evidenced':sum(s['state']=='not_evidenced' for s in group),'explicitly_contradicted':sum(s['state']=='explicitly_contradicted' for s in group),'unsupported':sum(s['requirement']['kind']==kind and not s['requirement']['assessable'] for s in states)}
    active=sum(WEIGHTS[k] for k,v in values.items() if v is not None)
    contributions={k:WEIGHTS[k]*v/active if v is not None else 0.0 for k,v in values.items()}
    return dict(score=sum(contributions.values()),components=values,contributions=contributions,weights=dict(WEIGHTS),counts=counts,requirements=states,missing_requirement_penalty=0,mandatory_review_needed=any(s['requirement']['level']=='mandatory' and s['state']!='matched' for s in states),interpretation='Positive textual evidence coverage, not competence; no extra missing-requirement penalty')
