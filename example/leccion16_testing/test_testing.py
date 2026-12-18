import unittest
from _testing import valid_title
# ES: TestCase agrupa casos normales y límites; assertTrue comprueba el resultado.
# EN: TestCase groups normal and boundary cases; assertTrue checks the result.
class TitleTests(unittest.TestCase):
    def test_valid_title(self):
        self.assertTrue(valid_title("Python"))
    def test_empty_title(self):
        self.assertFalse(valid_title(""))
    def test_whitespace(self):
        self.assertFalse(valid_title("   "))
