import unittest
from unittest.mock import patch
from calculator import addition, subtraction, multiplication, division, get_valid_number, get_valid_operation, get_continue_choice, show_menu, show_history, clear_history, calculate, run_calculator, main
from contextlib import redirect_stdout
from io import StringIO
class TestArithmetic(unittest.TestCase):
    def test_addition(self):
        result = addition(5, 3)
        self.assertEqual(result, 8)
    def test_subtraction(self):
        result = subtraction(5, 3)
        self.assertEqual(result, 2)
    def test_multiplication(self):
        result = multiplication(5, 3)
        self.assertEqual(result, 15)
    def test_division(self):
        with self.assertRaises(ValueError):
            division(10, 0)
    def test_addition_with_zero(self):
        result = addition(0, 5)
        self.assertEqual(result, 5)
    def test_addition_with_negative_numbers(self):
        result = addition(-5, 3)
        self.assertEqual(result, -2)
    def test_addition_with_float_precision(self):
        result = addition(0.1, 0.2)
        self.assertAlmostEqual(result, 0.3)
    # Testing edge cases subtraction with zero, negative numbers, and floats
    def test_subtraction_with_zero(self):
        result = subtraction(5, 0)
        self.assertEqual(result, 5)
    def test_subtraction_with_negative_numbers(self):
        result = subtraction(-5, 3)
        self.assertEqual(result, -8)
    def test_subtraction_with_floats(self):
        result = subtraction(5.5, 2.2)
        self.assertAlmostEqual(result, 3.3)
    # Testing edge cases multiplication with zero, negative numbers, and floats 
    def test_multiplication_with_zero(self):
        result = multiplication(0, 10)
        self.assertEqual(result, 0)
    def test_multiplication_with_negative_numbers(self):
        result = multiplication(-2, 3)
        self.assertEqual(result, -6)
    def test_multiplication_with_floats(self):
        result = multiplication(2.5, 4.1)
        self.assertAlmostEqual(result, 10.25)
    # Testing edge cases division with zero, negative numbers and floats
    def test_division_with_zero_numerator(self):
        result = division(0, 5)
        self.assertEqual(result, 0)
    def test_division_with_negative_numbers(self):
        result = division(-10, 2)
        self.assertEqual(result, -5)
    def test_division_with_floats(self):
        result = division(5.5, 2.2)
        self.assertAlmostEqual(result, 2.5)
    def test_division_with_small_positive_numbers(self):
        result = division(5, 0.001)
        self.assertAlmostEqual(result, 5000.0)
    def test_division_with_small_negative_numbers(self):
        result = division(5, -0.001)
        self.assertAlmostEqual(result, -5000.0)

class TestInputValidation(unittest.TestCase):
    def test_get_valid_number(self):
        with patch("builtins.input", side_effect=["hello", "5"]) as mock_input:
            number = get_valid_number()
        self.assertEqual(number, 5.0)
        self.assertEqual(mock_input.call_count, 2)
    def test_get_valid_number_with_multiple_invalid_inputs(self):
        with patch("builtins.input", side_effect=["abc", " ", "5"]) as mock_input:
            number = get_valid_number()
        self.assertEqual(number, 5.0)
        self.assertEqual(mock_input.call_count, 3)
    def test_get_valid_operation(self):
        with patch("builtins.input", side_effect=["%", "+"]) as mock_input:
            operation = get_valid_operation()
        self.assertEqual(operation, "+")
        self.assertEqual(mock_input.call_count, 2)
    def test_get_valid_operation_with_multiple_invalid_input(self):
        with patch("builtins.input", side_effect=["%", "hello", "x", "*"]) as mock_input:
            operation = get_valid_operation()
        self.assertEqual(operation, "*")
        self.assertEqual(mock_input.call_count, 4)
    def test_show_menu(self):
        with patch("builtins.input", side_effect=["9", "1"]) as mock_input:
            show_menu_result = show_menu({
                "1": {"name": "Option 1"}, 
                "2": {"name": "Option 2"}
            })
        self.assertEqual(mock_input.call_count, 2)
        self.assertEqual(show_menu_result, "1")
    def test_show_menu_with_multiple_invalid_input(self):
        with patch("builtins.input", side_effect=["0", "hello", "5", "2"]) as mock_input:
            show_menu_result = show_menu({
                "1": {"name": "Option 1"}, 
                "2": {"name": "Option 2"}
            })
        self.assertEqual(show_menu_result, "2")
        self.assertEqual(mock_input.call_count, 4)
    def test_get_continue_choice(self):
        with patch("builtins.input", side_effect=["maybe", "no"]) as mock_input:
            choice = get_continue_choice()
        self.assertEqual(choice, "no")
        self.assertEqual(mock_input.call_count, 2)
class TestCalculatorWorkflow(unittest.TestCase):
    def test_show_history_with_empty_history(self):
        output = StringIO()
        with redirect_stdout(output):
            show_history([])
        self.assertIn("No calculation has been performed yet.", output.getvalue())
    def test_show_history_with_non_empty_history(self):
        output = StringIO()
        with redirect_stdout(output):
            show_history([
                {"first_number": 5, "operation": "+", "second_number": 3, "result": 8},
                {"first_number": 10, "operation": "/", "second_number": 2, "result": 5}
            ])
        self.assertIn("5 + 3 = 8", output.getvalue())
        self.assertIn("10 / 2 = 5", output.getvalue())
    def test_clear_history(self):
        history_list = [{"first_number": 5, "operation": "+", "second_number": 3, "result": 8}]
        output = StringIO()
        with redirect_stdout(output):
            clear_history(history_list)
        self.assertEqual(history_list, [])
        self.assertIn("Calculation history cleared.", output.getvalue())
    def test_calculate(self):
        with patch("builtins.input", side_effect=["5", "+", "3"]):
            result = calculate()
        self.assertEqual(result, {'first_number': 5.0, 'operation': '+', 'second_number': 3.0, 'result': 8.0})
    def test_calculate_division(self):
        with patch("builtins.input", side_effect=["10", "/", "2"]) as mock_input:
            result = calculate()
        self.assertEqual(result, {
            'first_number': 10.0, 
            'operation': '/', 
            'second_number': 2.0, 
            'result': 5.0
        })
        self.assertEqual(mock_input.call_count, 3)
    def test_calculate_division_by_zero(self):
        with patch("builtins.input", side_effect=["10", "/", "0"]) as mock_input:
            result = calculate()
        self.assertIsNone(result)
        self.assertEqual(mock_input.call_count, 3) 
    def setUp(self):
        self.history_list = []
        self.captured_history = None
    def test_complete_run_calculator_workflow(self):
        with patch("builtins.input", side_effect=["5", "+", "3", "yes", "10", "/", "2", "no"]) as mock_input:
            run_calculator(self.history_list)
        self.assertEqual(self.history_list, [
            {
                "first_number": 5.0,
                "operation": "+",
                "second_number": 3.0,
                "result": 8.0
            },
            {
                "first_number": 10.0,
                "operation": "/",
                "second_number": 2.0,
                "result": 5.0
            }
        ])
        self.assertEqual(mock_input.call_count, 8)
    def fake_run_calculator(self, history):
        self.captured_history = history
        history.append({"result": 8.0})
    def test_run_calculator_failed_calculation(self):
        with patch("calculator.calculate", return_value=None):
            with patch("calculator.get_continue_choice", return_value="no"):
                with patch("calculator.show_result") as mock_show_result:
                    run_calculator(self.history_list)
                    mock_show_result.assert_not_called()
                self.assertEqual(self.history_list, [])
    def test_main(self):
        with patch("calculator.run_calculator") as mock_run:
            with patch("builtins.input", side_effect=["1", "4"]):
                main()
            mock_run.assert_called_once_with([])
    def test_complete_main_workflow(self):
        with patch("calculator.run_calculator", side_effect=self.fake_run_calculator):
            with patch("builtins.input", side_effect=["1", "4"]) as mock_input:
                main()
            self.assertEqual(self.captured_history, [{"result": 8.0}])

if __name__ == "__main__":
    unittest.main()
