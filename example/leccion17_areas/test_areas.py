import io
import math
import unittest
import _areas as area

# ES: Casos de uso completos prueban preguntas y reintentos, no solo las fórmulas.
# EN: Full use cases test prompts and retries, not only formulas.
class AreaTests(unittest.TestCase):
    def test_all_shapes(self):
        for text, expected in [("1\n4\n", "16.00"), ("2\n6\n3\n", "9.00"), ("3\n2\n", "12.57"), ("4\n5\n3\n", "15.00")]:
            with self.subTest(text=text):
                output = io.StringIO()
                area.run(io.StringIO(text), output)
                self.assertIn(expected + " m²", output.getvalue())

    def test_rejects_invalid_dimensions(self):
        for text in ["", "hello", "2m", "2,5", "0", "-2", "nan", "inf", "1e999"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                area.parse_positive(text)
        self.assertEqual(area.parse_positive(" 2.5 "), 2.5)

    def test_retries(self):
        output = io.StringIO()
        area.run(io.StringIO("0\n5\n1\nno\n0\n-1\nnan\n4\n"), output)
        self.assertEqual(output.getvalue().count("Invalid choice"), 2)
        self.assertEqual(output.getvalue().count("Invalid number"), 4)
        self.assertIn("16.00 m²", output.getvalue())

    def test_closed_input(self):
        for text in ["", "1\n", "2\n6\n"]:
            with self.subTest(text=text), self.assertRaises(EOFError):
                area.run(io.StringIO(text), io.StringIO())

    def test_numeric_range(self):
        for text in ["1\n1e308\n4\n", "1\n1e-300\n4\n"]:
            output = io.StringIO()
            area.run(io.StringIO(text), output)
            self.assertIn("Area out of range", output.getvalue())
            self.assertIn("16.00 m²", output.getvalue())

    def test_fractional_formulas(self):
        self.assertAlmostEqual(area.square_area(1.5), 2.25)
        self.assertAlmostEqual(area.triangle_area(2.5, 1.5), 1.875)
        self.assertAlmostEqual(area.circle_area(0.5), math.pi / 4)
        self.assertAlmostEqual(area.rectangle_area(2.5, 1.5), 3.75)
