import datetime as dt
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('revisao', Path(__file__).parents[1] / 'scripts' / 'revisao.py')
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)

class RevisaoTest(unittest.TestCase):
    def test_chamada_antiga(self):
        page = '<p>Edição de hoje · quarta-feira, 30 de dezembro de 2026</p>'
        self.assertIn('ALERTA', r.check_date(page, dt.date(2026,12,31)))
    def test_chamada_hoje(self):
        page = 'Edição de hoje · quinta-feira, 31 de dezembro de 2026'
        self.assertIn('OK limitado', r.check_date(page, dt.date(2026,12,31)))
    def test_inconclusivo(self):
        self.assertIn('INCONCLUSIVO', r.check_date('sem data', dt.date(2026,12,31)))
    def test_data_invalida(self):
        self.assertIsNone(r.edition_date('Edição de hoje · 31 de fevereiro de 2026'))

if __name__ == '__main__':
    unittest.main()
