import unittest

from lexer import tokenize
from parser import parse, ParseError, Twice, Number, BinOp
from parameters import evaluate
from symtable import Environment, check_program


class TestExtendedParser(unittest.TestCase):

    # Positive Test 1: Simple number
    def test_twice_number(self):
        tree = parse(tokenize("let x = twice(5);"))
        expr = tree.statements[0].expr

        self.assertIsInstance(expr, Twice)
        self.assertIsInstance(expr.expr, Number)
        self.assertEqual(expr.expr.value, 5)

        check_program(tree)
        self.assertEqual(evaluate(expr, Environment()), 10)

    # Positive Test 2: Arithmetic expression
    def test_twice_expression(self):
        tree = parse(tokenize("let x = twice(3 + 4);"))
        expr = tree.statements[0].expr

        self.assertIsInstance(expr, Twice)
        self.assertIsInstance(expr.expr, BinOp)
        self.assertEqual(expr.expr.op, "+")

        check_program(tree)
        self.assertEqual(evaluate(expr, Environment()), 14)

    # Positive Test 3: Nested twice
    def test_nested_twice(self):
        tree = parse(tokenize("let x = twice(twice(2));"))
        expr = tree.statements[0].expr

        self.assertIsInstance(expr, Twice)
        self.assertIsInstance(expr.expr, Twice)
        self.assertIsInstance(expr.expr.expr, Number)

        check_program(tree)
        self.assertEqual(evaluate(expr, Environment()), 8)

    # Negative Test 1: Missing expression
    def test_twice_empty(self):
        with self.assertRaises(ParseError):
            parse(tokenize("let x = twice();"))

    # Negative Test 2: Missing closing parenthesis
    def test_twice_missing_parenthesis(self):
        with self.assertRaises(ParseError):
            parse(tokenize("let x = twice(3 + 4;"))


if __name__ == "__main__":
    unittest.main()