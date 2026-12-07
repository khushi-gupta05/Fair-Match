import io,os,sys,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from fairmatch.app_service import prepare_rows,parse_resume
from fairmatch.pipeline import rank_candidates

class RobustnessTests(unittest.TestCase):
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'Duplicate'): prepare_rows('Python',[('a','Python work'),('b',' python  WORK ')])
    def test_empty_and_invalid_groups(self):
        for resumes,groups in [([('a',' ')],None),([('a','Python')],['0','1']),([('a','Python')],['unknown'])]:
            with self.assertRaises(ValueError): prepare_rows('Python',resumes,groups=groups)
    def test_no_dummy_semantic(self):
        rows=prepare_rows('Python',[('a','Python engineer')])
        for mode in ('semantic','hybrid'):
            with self.assertRaisesRegex(ValueError,'unavailable'): rank_candidates(rows,mode)
    def test_empty_pdf(self):
        from pypdf import PdfWriter
        buffer=io.BytesIO(); writer=PdfWriter();writer.add_blank_page(width=72,height=72);writer.write(buffer)
        with self.assertRaises(ValueError): parse_resume('empty.pdf',buffer.getvalue())
    def test_repeated_lexical(self):
        inputs=[('a','Python backend engineer'),('b','Java developer')]
        self.assertEqual(prepare_rows('Python',inputs),prepare_rows('Python',inputs))

@unittest.skipUnless(os.environ.get('FAIRMATCH_LIVE_TEST')=='1','Explicit opt-in local inference smoke test')
class LiveAppTests(unittest.TestCase):
    def test_all_modes_offline(self):
        from streamlit.testing.v1 import AppTest
        import streamlit as st
        from fairmatch.model_loader import load_model
        st.cache_resource.clear()
        class Upload(io.BytesIO):
            def __init__(self,name,text): super().__init__(text.encode());self.name=name
        uploads=[Upload('python.txt','Python backend engineer with Flask APIs and SQL.'),Upload('chef.txt','Chef preparing restaurant menus and kitchen meals.')]
        with patch.dict(os.environ,{'HF_HUB_OFFLINE':'1','TRANSFORMERS_OFFLINE':'1'}),patch('streamlit.file_uploader',return_value=uploads),patch('fairmatch.model_loader.load_model',wraps=load_model) as loader:
            app=AppTest.from_file(str(ROOT/'app/streamlit_app.py')).run(timeout=120)
            app.text_area[0].set_value('Python backend engineer required with Flask and SQL.')
            for mode in ('lexical','semantic','hybrid','hybrid_v3'):
                app.selectbox[0].select(mode);app.button[0].click().run(timeout=120)
                self.assertFalse(app.exception);self.assertFalse(app.error)
                rows=app.session_state['results']['rows']
                self.assertEqual(rows[0]['filename'],'python.txt')
                if mode in ('hybrid','hybrid_v3'):
                    for r in rows:self.assertAlmostEqual(r['ranking_score'],sum(r['hybrid_components']['contributions'].values()))
            app.checkbox[0].check().run();app.text_input[0].set_value('0,1')
            app.selectbox[1].select('equal');app.button[0].click().run(timeout=120)
            self.assertFalse(app.exception);self.assertFalse(app.error)
            self.assertEqual(len(app.session_state['results']['rows']),2)
            self.assertTrue(app.warning) # insufficient population for top-10 fairness view
            self.assertEqual(loader.call_count,1) # resource reused across modes/reruns
