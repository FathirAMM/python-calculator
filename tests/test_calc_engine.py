import unittest

from calc_engine import CalcError, Calculator, format_number, safe_eval


class SafeEvalTests(unittest.TestCase):
    def test_basic_math_and_order(self):
        self.assertEqual(safe_eval("2+3*4"), 14)
        self.assertEqual(safe_eval("(2+3)*4"), 20)
        self.assertEqual(safe_eval("-5+2"), -3)
        self.assertEqual(safe_eval("7%3"), 1)
        self.assertEqual(safe_eval("2**10"), 1024)

    def test_refuses_code(self):
        for text in ["__import__('os').system('echo hi')", "open('x')", "a+1", "[1,2]", "'a'*3"]:
            with self.assertRaises(CalcError):
                safe_eval(text)

    def test_errors(self):
        with self.assertRaises(CalcError):
            safe_eval("1/0")
        with self.assertRaises(CalcError):
            safe_eval("9**99999")
        with self.assertRaises(CalcError):
            safe_eval("2+")
        with self.assertRaises(CalcError):
            safe_eval("")

    def test_format_number(self):
        self.assertEqual(format_number(4.0), "4")
        self.assertEqual(format_number(0.1 + 0.2), "0.3")
        self.assertEqual(format_number(7), "7")


class CalculatorTests(unittest.TestCase):
    def test_typing_and_equals(self):
        calc = Calculator()
        for key in "12+3":
            calc.press(key)
        self.assertEqual(calc.equals(), "15")

    def test_digit_after_equals_starts_fresh(self):
        calc = Calculator()
        for key in "2*3":
            calc.press(key)
        calc.equals()
        self.assertEqual(calc.press("9"), "9")

    def test_operator_after_equals_continues(self):
        calc = Calculator()
        for key in "2*3":
            calc.press(key)
        calc.equals()
        calc.press("+")
        calc.press("1")
        self.assertEqual(calc.equals(), "7")

    def test_error_clears_and_backspace(self):
        calc = Calculator()
        for key in "5/0":
            calc.press(key)
        self.assertTrue(calc.equals().startswith("Error"))
        self.assertEqual(calc.expression, "")
        calc.press("4")
        calc.press("5")
        self.assertEqual(calc.backspace(), "4")
        self.assertEqual(calc.clear(), "")


if __name__ == "__main__":
    unittest.main()
