"""
CS379 Final Project
Negative Tests for USILang

Tests lexer, parser, semantic, and runtime errors.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent


class TestNegativeCases(unittest.TestCase):

    def run_source(self, source):
        """Execute a saved USILang program through the CLI."""

        with tempfile.TemporaryDirectory() as folder:
            source_file = Path(folder) / "test_program.txt"
            source_file.write_text(source, encoding="utf-8")

            result = subprocess.run(
                [
                    sys.executable,
                    str(PROJECT_DIR / "run_event.py"),
                    str(source_file),
                ],
                cwd=PROJECT_DIR,
                capture_output=True,
                text=True,
            )

        return result

    # Test 1: Invalid token - Lexer
    def test_invalid_token(self):
        result = self.run_source("let x = @;")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("LexError", result.stderr)

    # Test 2: Invalid syntax - Parser
    def test_invalid_syntax(self):
        result = self.run_source("let x = 2 + ;")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ParseError", result.stderr)

    # Test 3: Undeclared variable - Symbol Table
    def test_undeclared_variable(self):
        result = self.run_source("let x = y + 1;")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SemanticError", result.stderr)

    # Test 4: Duplicate declaration - Symbol Table
    def test_duplicate_declaration(self):
        result = self.run_source(
            "let x = 5;\n"
            "let x = 10;"
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Duplicate declaration", result.stderr)

    # Test 5: Division by zero - Evaluation
    def test_division_by_zero(self):
        result = self.run_source("let x = 10 / 0;")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ZeroDivisionError", result.stderr)

    # Test 6: Empty twice expression - Parser
    def test_twice_empty(self):
        result = self.run_source("let x = twice();")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ParseError", result.stderr)

    # Test 7: Missing parenthesis in twice - Parser
    def test_twice_missing_parenthesis(self):
        result = self.run_source("let x = twice(5 + 3;")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ParseError", result.stderr)

    # Test 8: Valid program should succeed
    def test_valid_program(self):
        result = self.run_source(
            "let groups = 3;\n"
            "let attendees = 2 + groups * 4;\n"
            "attendees = attendees + 1;"
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("attendees = 15", result.stdout)

    # Test 9: Valid twice expression should succeed
    def test_valid_twice(self):
        result = self.run_source("let x = twice(3 + 4);")

        self.assertEqual(result.returncode, 0)
        self.assertIn("x = 14", result.stdout)

    # Test 10: Wrong number of function arguments - PA7
    def test_wrong_arity_call(self):
        from parameters import Closure, FunctionDecl
        from parser import Number
        from symtable import Environment

        env = Environment()

        function = FunctionDecl(
            ["a", "b"],
            Number(0, 1)
        )

        closure = Closure(function, env)

        # Test too few and too many arguments
        for args in ([5], [5, 10, 15]):
            with self.subTest(args=args):
                with self.assertRaisesRegex(TypeError, "Wrong arity"):
                    closure.call(args, env)

        # Test 11: Undefined method - PA8
    def test_undefined_method(self):
        from dispatcher import ClassDecl, build_vtable, USIObject, dispatch

        dog_class = ClassDecl("Dog", {})
        dog_vtable = build_vtable(dog_class)
        dog = USIObject(dog_vtable, {})

        with self.assertRaisesRegex(AttributeError, "Dog.*fly"):
            dispatch(dog, "fly", [], None)

if __name__ == "__main__":
    unittest.main()