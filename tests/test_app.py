import sys,io,zipfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from fairmatch.app_service import parse_resume,prepare_rows
from fairmatch.pipeline import rank_candidates

class AppTests(unittest.TestCase):
    def test_txt(self): self.assertEqual(parse_resume('a.txt',b'Python developer'),'Python developer')
    def test_invalid(self):
        for name,data in [('a.exe',b'abc'),('a.txt',b''),('a.pdf',b'bad')]:
            with self.assertRaises(Exception): parse_resume(name,data)
    def test_docx(self):
        data=io.BytesIO()
        with zipfile.ZipFile(data,'w') as z:
            z.writestr('word/document.xml','<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Python</w:t></w:r></w:p></w:body></w:document>')
        self.assertEqual(parse_resume('a.docx',data.getvalue()),'Python')
    def test_live_lexical_integration(self):
        rows=prepare_rows('Python required',[('a.txt','Python engineer'),('b.txt','Java engineer')])
        result=rank_candidates(rows,'lexical')
        self.assertEqual(result[0]['filename'],'a.txt')
        self.assertFalse(rows[0]['semantic_available'])
    def test_ui_smoke(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_file(str(ROOT/'app/streamlit_app.py')).run(timeout=30)
        self.assertEqual(len(app.exception),0)
        app.button[0].click().run()
        self.assertEqual(len(app.exception),0)
        self.assertTrue(app.error)
