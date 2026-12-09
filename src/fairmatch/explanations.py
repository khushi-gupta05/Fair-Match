"""Conservative lexical evidence; not attribution of transformer scores."""
import re

VERSION = 'lexical-evidence-v2'
SKILLS = {s: (s,) for s in (
    'python', 'java', 'javascript', 'c++', 'sql', 'machine learning', 'deep learning',
    'tensorflow', 'pytorch', 'pandas', 'numpy', 'react', 'html', 'css', 'django',
    'flask', 'fastapi', 'android', 'kotlin', 'swift', 'flutter', 'mysql', 'postgresql',
    'mongodb', 'aws', 'azure', 'docker', 'kubernetes', 'git', 'data analysis',
    'data visualization', 'statistics', 'spark', 'linux', 'redis', 'asyncio',
    'microservices', 'communication', 'leadership', 'testing')}
SKILLS.update({'nlp': ('nlp', 'natural language processing'),
               'scikit-learn': ('scikit-learn', 'sklearn'),
               'node.js': ('node.js', 'nodejs'), 'rest api': ('rest api', 'rest apis'),
               'api': ('api', 'apis')})
SKILLS.update({s: (s,) for s in ('ios', 'swiftui', 'playstore', 'appstore', 'offline-first',
    'react-native', 'hive', 'dbt', 'trino', 'elt', 'etl', 'presto', 'celery', 'grpc',
    'feature-store', 'cuda', 'vector-database', 'retrieval', 'ssr', 'typescript',
    'webpack', 'tailwind', 'nextjs', 'testing-library')})
SKILLS['postgresql'] = ('postgresql', 'postgres')
# Ambiguous short words are retained only as reviewable mentions, not coverage evidence.
SKILLS.update({s: (s,) for s in ('push', 'compose', 'batch', 'metrics')})


def evidence(text):
    """Return exact half-open character spans and conservative clause context.

    Negation/optionality use the containing sentence/clause; complex scope is
    flagged rather than interpreted as a confirmed qualification requirement.
    """
    if not isinstance(text, str):
        raise ValueError('Text must be a string')
    found = []
    for skill, aliases in SKILLS.items():
        for alias in aliases:
            for m in re.finditer(r'(?<![\w+])'+re.escape(alias)+r'(?![\w+])', text, re.I):
                start = max(text.rfind(c, 0, m.start()) for c in ';\n!?')+1
                ends = [text.find(c, m.end()) for c in ';\n!?']
                end = min((i for i in ends if i >= 0), default=len(text))
                boundaries = [b.end() for b in re.finditer(r'\.\s+', text[:m.start()])]
                start = max([start, *boundaries])
                stop = re.search(r'\.\s+', text[m.end():])
                if stop:
                    end = min(end, m.end()+stop.start())
                clause = text[start:end]
                uncertain = bool(re.search(r'\b(no|not|without|lack|lacks|lacking)\b', clause, re.I))
                optional = bool(re.search(r'\b(preferred|optional|desirable)\b|nice.to.have|considered a plus', clause, re.I))
                required = bool(re.search(r'\b(required|must|mandatory)\b', clause, re.I))
                found.append({'skill': skill, 'start': m.start(), 'end': m.end(), 'text': m.group(),
                              'context': clause, 'status': 'uncertain_negation' if uncertain else
                              'ambiguous_term' if skill in ('push', 'compose', 'batch', 'metrics') else 'mentioned',
                              'requirement': 'ambiguous' if required and optional else
                              'optional' if optional else 'required' if required else 'unspecified'})
    # Prefer the compound match over a contained generic alias (REST API vs API).
    return sorted([r for r in found if not any(other['start'] <= r['start'] and other['end'] >= r['end']
                   and other['end']-other['start'] > r['end']-r['start'] for other in found)],
                  key=lambda r: (r['start'], r['skill']))


def experience_evidence(text):
    """Explicit year mentions only; no inferred total or overlapping-date sums."""
    return [{'start': m.start(), 'end': m.end(), 'text': m.group(),
             'status': 'year_mention_not_verified_total'} for m in
            re.finditer(r'\b\d+(?:\.\d+)?(?:\s*[-–]\s*\d+)?\+?\s+years?\b', text, re.I)]


def explain(resume, job):
    r, j = evidence(resume), evidence(job)
    rs = {x['skill'] for x in r if x['status'] == 'mentioned'}
    js = {x['skill'] for x in j if x['status'] == 'mentioned'}
    matches = sorted(rs & js)
    return {'version': VERSION, 'kind': 'lexical_evidence_not_model_attribution',
            'resume_evidence': r, 'job_evidence': j, 'matched_mentions': matches,
            'not_evidenced_in_resume': sorted(js-rs),
            'mention_coverage': len(matches)/len(js) if js else None,
            'coverage_status': 'defined' if js else 'unknown_no_affirmative_job_skills',
            'resume_experience_mentions': experience_evidence(resume),
            'job_experience_mentions': experience_evidence(job),
            'experience_compatibility': 'not_determined',
            'limitations': 'Mentions do not prove proficiency. Absence is not lack of skill. Negation scope requires review. No hybrid score or school qualification inference.'}


def rank_change(original_rank, experimental_rank, policy):
    if policy not in ('equal', 'proportional'):
        raise ValueError('Expected an experimental mitigation policy')
    if any(type(x) is not int or x < 1 for x in (original_rank, experimental_rank)):
        raise ValueError('Ranks must be positive integers')
    return {'policy': policy, 'original_rank': original_rank, 'experimental_rank': experimental_rank,
            'positions_gained': original_rank-experimental_rank,
            'reason': 'Experimental group allocation and selected-prefix ordering; relevance score unchanged. School group is not qualification.'}
