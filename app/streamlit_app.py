"""FairMatch research prototype. Run with streamlit run app/streamlit_app.py."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import streamlit as st
import pandas as pd
from fairmatch.app_service import parse_resume,prepare_rows
from fairmatch.app_ranking import rank_candidates
from fairmatch.fairness import group_metrics

st.set_page_config(page_title='FairMatch | Candidate review',page_icon='⚖',layout='wide')
st.title('FairMatch')
st.caption('Evidence-led candidate review · Research prototype')
st.info('Supports human review, not automated hiring decisions. Extracted credentials are unverified; lexical evidence is not Transformer attribution.')

@st.cache_resource
def model():
    from fairmatch.model_loader import load_model
    return load_model()

with st.sidebar:
    st.header('Review settings')
    mode=st.selectbox('Matching method',['lexical','semantic','hybrid','hybrid_v3'],format_func=lambda value: {'hybrid':'Hybrid v1 (original)','hybrid_v3':'Hybrid v3 (corrected partial evidence)'}.get(value,value))
    consent=st.checkbox('I have legitimate, voluntarily supplied binary group labels for this audit')
    labels=st.text_input('Group labels in upload order (0,1,...)',disabled=not consent)
    policy=st.selectbox('Experimental mitigation',['baseline','equal','proportional'] if consent else ['baseline'])
    st.caption('No group attributes are inferred from resumes. Labels are session-only and must have a justified meaning. Quotas are not a fairness guarantee.')

job=st.text_area('Job description',height=180,max_chars=20000)
files=st.file_uploader('Resumes · PDF, DOCX or UTF-8 TXT',type=['pdf','docx','txt'],accept_multiple_files=True)
st.caption('Up to 30 resumes, 5 MB each. Text PDFs only; parsing may lose layout. Preview extracted text before relying on results.')
if st.button('Review candidates',type='primary'):
    st.session_state.pop('results',None)
    try:
        if not files: raise ValueError('Upload at least one resume.')
        groups=None
        if consent:
            groups=[x.strip() for x in labels.split(',')]
            if len(groups)!=len(files) or any(x not in ('0','1') for x in groups): raise ValueError('Supply exactly one 0/1 label per uploaded resume.')
            if policy!='baseline' and len(set(groups))<2: raise ValueError('Mitigation requires both groups in this candidate set.')
        resumes=[]
        for f in files:
            try: resumes.append((f.name,parse_resume(f.name,f.getvalue())))
            except Exception as exc: raise ValueError(f'{f.name}: could not parse this file. {exc}') from exc
        with st.spinner('Preparing evidence and rankings…'):
            rows=prepare_rows(job,resumes,model() if mode!='lexical' else None,groups)
            result=rank_candidates(rows,mode,policy)
            if mode=='lexical':
                for r in result: r.pop('hybrid_components',None); r['transformer_score']=None
            st.session_state.results={'rows':result,'groups':groups is not None,'mode':mode,'policy':policy}
    except Exception as exc:
        st.error(str(exc))
        if mode!='lexical': st.caption('Semantic modes require a locally cached MiniLM model. No automatic model download is attempted; lexical mode remains available.')

saved=st.session_state.get('results')
if saved:
    result=saved['rows']
    st.subheader(f"Results · {saved['mode']} · {saved['policy']}")
    st.caption('Results correspond to the last submitted inputs. Submit again after changing files or settings. Scores are not probabilities.')
    table=pd.DataFrame([{k:r[k] for k in ('candidate_id','filename','rank','baseline_rank','ranking_score','positions_gained')} for r in result])
    st.dataframe(table,hide_index=True,use_container_width=True)
    st.download_button('Download complete results (JSON)',json.dumps(saved,indent=2,ensure_ascii=False),file_name='fairmatch_review.json',mime='application/json')
    choices={r['candidate_id']:r for r in result}
    selected=st.multiselect('Compare candidates',list(choices),default=list(choices)[:2],max_selections=3)
    for column,cid in zip(st.columns(max(1,len(selected))),selected):
        with column:
            r=choices[cid]; st.subheader(cid); st.caption(r['filename'])
            st.metric('Ranking score',f"{r['ranking_score']:.4f}")
            st.write(r['rank_reason'])
            explanation=r['lexical_explanation']
            st.write('Matched mentions:',', '.join(explanation['matched_mentions']) or 'None detected')
            st.write('Not evidenced (not confirmed absent):',', '.join(explanation['not_evidenced_in_resume']) or 'None detected')
            if 'hybrid_components' in r:
                with st.expander('Experimental hybrid components and unknowns'):
                    st.json(r['hybrid_components'])
                    st.caption('These contributions explain the ranking score only when a hybrid mode is selected.')
                    if saved['mode']=='hybrid_v3':
                        st.caption('Null components are unavailable, not zero competence. Coverage uses job-fixed assessable requirements. Unsupported traits are excluded consistently; not-evidenced items receive no evidence credit, not a confirmed-absence label. No extra missing-requirement penalty.')
            with st.expander('Evidence · skills, requirements and experience'): st.json(explanation)
            with st.expander('Parsed resume preview'): st.text(r['resume_text'])
    if saved['groups']:
        st.subheader('Exploratory group audit')
        if len(result)<10 or len({r['is_top_school'] for r in result})<2:
            st.warning('At least 10 candidates and both groups are required for this top-10 audit view.')
        else:
            metrics=[]
            for name,order in [('Original',sorted(result,key=lambda r:r['baseline_rank'])),('Displayed',result)]:
                metrics.extend({'ranking':name,**m} for m in group_metrics(order,10))
            frame=pd.DataFrame(metrics)
            st.dataframe(frame,hide_index=True)
            st.bar_chart(frame.pivot(index='group',columns='ranking',values='selection_rate'))
            st.caption('Selection rates divide selections by available group size. Exposure uses a position-discount proxy. No demographic fairness conclusion follows.')

with st.expander('Methodology, privacy and limitations'):
    st.markdown('''TF-IDF is fitted to this uploaded batch. Semantic matching uses cached MiniLM cosine similarity.
Hybrid weights are untuned priors (60/20/15/5); unknown components are omitted and weights renormalized.
Hybrid v1 retains original all-or-unknown aggregation. Hybrid v3 uses partial evidence coverage with job-fixed assessability; unknown evidence is not confirmed absence. Mitigation changes ranks, not scoring contributions.
Experience and degree extraction are narrow lexical rules, not credential verification.
Mandatory gaps request human review, never automatic rejection. Allocation methods are experimental, not default hiring policies.
Uploaded text is processed in memory and retained in this browser session; the app does not intentionally write it to disk.
The shared model resource is cached, but uploaded texts are not globally cached. Downloaded results contain personal data.
Do not deploy publicly without authentication, access controls and an appropriate privacy review.
This application has not established hybrid superiority, causal explanations or demographic fairness.''')
if st.button('Clear session results'):
    st.session_state.pop('results',None); st.rerun()
