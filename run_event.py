"""
CS379 Final Project
USILang Source File Runner

Connects:
PA2 Lexer
PA3 Parser
PA4 Symbol Table
PA7 Evaluation
"""

import sys
from pathlib import Path

from lexer import tokenize, LexError
from parser import parse, Declaration, Assignment, ParseError
from symtable import Environment, check_program, SemanticError
from parameters import Cell, evaluate, assign_through


def run(source):
    # Step 1: Tokenize source code
    tokens = tokenize(source)

    # Step 2: Build the AST
    tree = parse(tokens)

    # Step 3: Check variable declarations
    check_program(tree)

    # Step 4: Create a runtime environment
    runtime = Environment()

    last_name = None

    # Step 5: Execute statements
    for stmt in tree.statements:

        if not isinstance(stmt, (Declaration, Assignment)):
            raise TypeError(
                f"Unsupported statement: {type(stmt).__name__}"
            )

        value = evaluate(stmt.expr, runtime)

        if isinstance(stmt, Declaration):
            runtime.define(stmt.name, Cell(value))

        elif isinstance(stmt, Assignment):
            assign_through(runtime, stmt.name, value)

        last_name = stmt.name

    if last_name is None:
        raise ValueError("Program contains no statements")

    # Return the final assigned variable and its value
    final_value = runtime.resolve(last_name).value

    return last_name, final_value


def main():

    if len(sys.argv) != 2:
        print(
            "Usage: python run_event.py <source_file>",
            file=sys.stderr
        )
        return 2

    try:
        # Read the saved source file
        filename = sys.argv[1]
        source = Path(filename).read_text(encoding="utf-8")

        # Execute the program
        name, value = run(source)

        # Display the result
        print(f"{name} = {value}")

        return 0

    except (
        OSError,
        LexError,
        ParseError,
        SemanticError,
        ZeroDivisionError,
        ValueError,
        TypeError
    ) as error:

        print(
            f"{type(error).__name__}: {error}",
            file=sys.stderr
        )

        return 1


if __name__ == "__main__":
    sys.exit(main())