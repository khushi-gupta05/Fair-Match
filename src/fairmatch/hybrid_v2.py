"""Versioned contextual requirements; frozen v1 remains unchanged."""
import math
import re
from .hybrid import WEIGHTS, structured as legacy_structured
from .explanations import evidence

def requirements(text):
    output=[]
    for match in re.finditer(r'.+?(?:[;\n!?]|\.(?=\s|$)|$)',text,re.S):
        clause=match.group().strip()
        negative=bool(re.search(r'\b(no|not|without|lack|lacks|lacking|or)\b',clause,re.I))
        mandatory=bool(re.search(r'\b(required|must|mandatory)\b',clause,re.I))
        optional=bool(re.search(r'\b(preferred|optional|desirable)\b|considered a plus|nice.to.have',clause,re.I))
        expected=bool(re.search(r'candidates? should demonstrate|we expect|experience with|proficiency in',clause,re.I))
        level='unknown' if negative or (mandatory and optional) else 'mandatory' if mandatory else 'optional' if optional else 'expected' if expected else 'unknown'
        # Preserve lexical aliases/spans; legacy numeric/degree extraction reused conservatively.
        items=[{'kind':'skill','name':e['skill']} for e in evidence(clause) if e['status']=='mentioned']
        items += [x for x in legacy_structured(clause) if x['kind']!='skill']
        for item in items: output.append({**item,'level':level,'text':clause,'start':match.start(),'end':match.end()})
    return output

def score(resume,job,cosine):
    if not math.isfinite(cosine) or not -1<=cosine<=1: raise ValueError('Invalid cosine')
    req={}
    for x in requirements(job):
        if x['level'] not in ('mandatory','expected'): continue
        k=x['kind'],x['name']
        if k not in req or x['level']=='mandatory': req[k]=x
    for kind,name in list(req):
        if kind=='experience':req.pop(('skill',name),None)
    resume_skills={e['skill'] for e in evidence(resume) if e['status']=='mentioned'}
    other=legacy_structured(resume);states=[]
    for (kind,name),r in sorted(req.items()):
        supported=name in resume_skills if kind=='skill' else any(x['kind']==kind and x['name']==name and x.get('years',0)>=r.get('years',0) for x in other)
        states.append({'requirement':r,'state':'supported' if supported else 'unknown','component':{'skill':'skills','experience':'experience','qualification':'qualifications'}[kind]})
    values={'semantic':(cosine+1)/2}
    for c in ('skills','experience','qualifications'):
        selected=[s for s in states if s['component']==c]
        values[c]=1.0 if selected and all(s['state']=='supported' for s in selected) else None
    active=sum(WEIGHTS[k] for k,v in values.items() if v is not None)
    contributions={k:WEIGHTS[k]*v/active if v is not None else 0.0 for k,v in values.items()}
    return dict(score=sum(contributions.values()),components=values,contributions=contributions,weights=dict(WEIGHTS),requirements=states,mandatory_status='none_recognized' if not any(s['requirement']['level']=='mandatory' for s in states) else 'review_needed' if any(s['requirement']['level']=='mandatory' and s['state']=='unknown' for s in states) else 'supported_evidence',missing_requirement_penalty=0)
