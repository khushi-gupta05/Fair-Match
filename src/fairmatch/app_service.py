"""Upload parsing and live scoring adapters. No persistence of uploaded documents."""
import io
import zipfile
from pathlib import Path
from defusedxml import ElementTree

def parse_resume(name, data):
    if not data or len(data)>5*1024*1024: raise ValueError('Resume must be between 1 byte and 5 MB.')
    suffix=Path(name).suffix.lower()
    if suffix=='.txt': text=data.decode('utf-8-sig')
    elif suffix=='.pdf':
        from pypdf import PdfReader
        reader=PdfReader(io.BytesIO(data))
        if reader.is_encrypted or len(reader.pages)>30: raise ValueError('Use an unencrypted PDF with at most 30 pages.')
        text='\n'.join(p.extract_text() or '' for p in reader.pages)
    elif suffix=='.docx':
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            if sum(i.file_size for i in z.infolist())>20*1024*1024: raise ValueError('DOCX expanded size exceeds limit.')
            xml=ElementTree.fromstring(z.read('word/document.xml'))
            ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            text='\n'.join(
                ''.join(t.text or '' for t in p.findall('.//w:t',ns)) for p in xml.findall('.//w:p',ns))
    else: raise ValueError('Supported formats: PDF, DOCX, UTF-8 TXT.')
    if not text.strip() or len(text)>100000: raise ValueError('No usable text or text exceeds 100,000 characters. Scans need OCR externally.')
    return text

def prepare_rows(job,resumes,encoder=None,groups=None):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    if not job.strip() or len(job)>20000: raise ValueError('Enter a job description of 1–20,000 characters.')
    if not 1<=len(resumes)<=30: raise ValueError('Upload 1–30 resumes.')
    if any(not isinstance(text,str) or not text.strip() or len(text)>100000 for _,text in resumes):
        raise ValueError('Every resume needs usable text of at most 100,000 characters.')
    normalized=[' '.join(text.split()).casefold() for _,text in resumes]
    if len(set(normalized))!=len(normalized):
        raise ValueError('Duplicate resume text detected. Remove duplicate uploads before ranking.')
    if groups is not None and (len(groups)!=len(resumes) or any(str(g) not in ('0','1') for g in groups)):
        raise ValueError('Supply one binary group label per resume.')
    texts=[job]+[r[1] for r in resumes]
    matrix=TfidfVectorizer().fit_transform(texts)
    lexical=cosine_similarity(matrix[1:],matrix[:1]).ravel()
    semantic=None
    if encoder is not None:
        embeddings=encoder.encode(texts,normalize_embeddings=True)
        semantic=cosine_similarity(embeddings[1:],embeddings[:1]).ravel().clip(-1,1)
    rows=[]
    for i,(name,text) in enumerate(resumes):
        rows.append({'job_id':'uploaded_job','candidate_id':f'candidate_{i+1:03}', 'filename':name,
                     'resume_text':text,'job_text':job,'tfidf_score':str(float(lexical[i])),
                     'transformer_score':str(float(semantic[i])) if semantic is not None else '0',
                     'semantic_available':semantic is not None,'is_top_school':str(groups[i]) if groups else '0'})
    for score,rank in [('tfidf_score','tfidf_rank'),('transformer_score','transformer_rank')]:
        for pos,r in enumerate(sorted(rows,key=lambda r:(-float(r[score]),r['candidate_id'])),1): r[rank]=str(pos)
    return rows
