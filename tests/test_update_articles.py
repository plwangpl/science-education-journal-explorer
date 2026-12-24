import importlib.util
from pathlib import Path
import unittest
P=Path(__file__).resolve().parents[1]/'scripts/update_articles.py'
spec=importlib.util.spec_from_file_location('updater',P)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class PipelineTests(unittest.TestCase):
    def test_date_priority(self):
        self.assertEqual(mod.published_date({'published':{'date-parts':[[2025,2,2]]},'published-online':{'date-parts':[[2024,12,25]]}}),'2024-12-25')
    def test_doi_normalization(self):
        x=mod.clean_record({'DOI':' 10.1234/ABC  ','title':['Study of <i>Scientific Inquiry</i>'],'published':{'date-parts':[[2026,5,1]]}})
        self.assertEqual(x['doi'],'10.1234/abc')
        self.assertEqual(x['title'],'Study of Scientific Inquiry')
        self.assertEqual(x['method'],'unknown')
        self.assertEqual(x['designs'],[])
    def test_editorials_excluded(self):
        self.assertIsNone(mod.clean_record({'DOI':'10.1234/test','title':['Correction: Sample'],'published':{'date-parts':[[2026,5,1]]}}))
    def test_methods(self):
        self.assertEqual(mod.classify('A mixed-methods study','')[0],'mixed')
        self.assertEqual(mod.classify('An investigation','Structural equation modeling was used')[0],'quantitative')
        self.assertEqual(mod.classify('A study of science education','')[0],'unknown')
    def test_design_rules(self):
        self.assertIn('case-study',mod.infer_designs('An embedded case study',''))
        self.assertIn('meta-analysis',mod.infer_designs('A meta-analysis of evidence',''))
        self.assertEqual(mod.infer_designs('Learning in science',''),[])
    def test_leap_year(self):
        import datetime as dt
        self.assertEqual(mod.subtract_years(dt.date(2024,2,29),10),dt.date(2014,2,28))
if __name__=='__main__': unittest.main()
