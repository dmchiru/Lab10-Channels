# CS 379 Final Project — Build Your Programming Language

## USILang Interpreter

- **Course:** CS 379 — Programming Languages
- **Semester:** Fall 2026
- **Language:** Python 3.14.3
- **Repository:** https://github.com/dmchiru/Lab10-Channels
- **Branch:** `main`

---

## 1. Project Overview

This project integrates the programming language concepts developed throughout PA1–PA10 into one repository.

USILang is a small educational programming language that supports variable declarations, assignments, arithmetic expressions, and semantic checking.

The project also includes an additional language feature called `twice(expr)`, which evaluates an arithmetic expression and multiplies the result by two.

The main interpreter connects lexical analysis, parsing, semantic checking, and expression evaluation.

Additional modules preserve the programming language concepts developed throughout the semester, including scope resolution, activation records, parameter passing, closures, dynamic dispatch, garbage collection, and channels.

The project can be executed from a terminal without requiring an IDE.

---

## 2. Language Features

USILang supports:

- Variable declarations using `let`
- Variable assignments
- Integer arithmetic
- Addition, subtraction, multiplication, and division
- Parenthesized expressions
- Variable references
- Detection of undeclared variables
- Detection of duplicate declarations
- Error reporting for invalid tokens and syntax
- The `twice(expr)` language extension

### Example Program

```text
let groups = 3;
let attendees = 2 + groups * 4;
attendees = attendees + 1;
```

Expected output:

```text
attendees = 15
```

If `groups` is changed to `5`, the result becomes:

```text
attendees = 23
```

---

## 3. Architecture

The main USILang execution pipeline is coordinated by `run_event.py`.

### Main Interpreter Pipeline

```text
                USILang Source File
                    (.txt file)
                         |
                         v
                  PA2: Lexer
                   lexer.py
                         |
                         v
                    Tokens
                         |
                         v
                  PA3: Parser
                   parser.py
                         |
                         v
                Abstract Syntax Tree
                         |
                         v
              PA4: Semantic Checker
                   symtable.py
                         |
                         v
               PA7: Expression Evaluation
                   parameters.py
                         |
                         v
                Runtime Environment
                   Cell Objects
                         |
                         v
                    Final Result
```

The grammar is defined in `usilang.bnf` (PA1) and describes the valid structure of the source language.

The interpreter follows the major stages developed during the semester:

1. The Lexer converts source text into tokens.
2. The Parser converts tokens into an Abstract Syntax Tree (AST).
3. The Semantic Checker verifies declarations and variable references.
4. The Evaluator executes expressions and updates runtime values.
5. The runner displays the final result.

Declaration metadata is maintained separately from runtime values.

Runtime variable values are stored using `Cell` objects. A variable declaration creates a Cell, while an assignment updates the existing Cell.

### Additional Runtime Components

The repository also includes the runtime components developed in PA5–PA10.

```text
          Additional Runtime Components
          -----------------------------

          PA5: Scope Resolution
               scope_resolver.py

          PA6: Activation Records
               frames.py

          PA7: Parameters and Closures
               parameters.py

          PA8: Dynamic Dispatch
               dispatcher.py

          PA9: Reference-Counting Heap
               gc_heap.py
                      |
                      v
          PA10: Channels and Ownership
               channels.py
```

These components retain their individual Python APIs and original verification tests.

Not every runtime component is represented directly by a USILang source-language statement. For example, parameter passing, method dispatch, garbage collection, and channels can be tested through their Python APIs.

### Project Components

| PA | Component | File |
|---|---|---|
| PA1 | USILang Grammar | `usilang.bnf` |
| PA2 | Lexer | `lexer.py` |
| PA3 | Parser | `parser.py` |
| PA4 | Symbol Table | `symtable.py` |
| PA5 | Scope Resolver | `scope_resolver.py` |
| PA6 | Activation Records | `frames.py` |
| PA7 | Parameters and Closures | `parameters.py` |
| PA8 | VTable Dispatcher | `dispatcher.py` |
| PA9 | Garbage Collector | `gc_heap.py` |
| PA10 | Channels | `channels.py` |

---

## 4. Installation and Requirements

### Requirements

- Python 3
- Python version used for verification: 3.14.3
- Git, if cloning the repository

The project uses Python standard-library modules and does not require third-party packages for its included interpreter and tests.

### Clone the Repository

Open PowerShell or another terminal and run:

```bash
git clone https://github.com/dmchiru/Lab10-Channels.git
cd Lab10-Channels
```

Check the installed Python version:

```bash
python --version
```

The version used during development and verification was:

```text
Python 3.14.3
```

All commands in this README should be executed from the repository's root directory.

An IDE is not required.

---

## 5. Running USILang Programs

### Example 1: Original Event Program

Command:

```bash
python run_event.py examples/event.txt
```

Expected output:

```text
attendees = 15
```

### Example 2: Event Program with Five Groups

Command:

```bash
python run_event.py examples/event_five.txt
```

Expected output:

```text
attendees = 23
```

### Example 3: Language Extension

Command:

```bash
python run_event.py examples/twice_example.txt
```

Expected output:

```text
x = 14
```

These programs are read directly from saved source files.

The runner processes their contents through the Lexer, Parser, Semantic Checker, and Evaluator.

Valid programs return exit status `0`.

Invalid programs report an error and return a nonzero exit status.

---

## 6. Language Extension: twice(expr)

### Description

The custom language extension is `twice(expr)`.

This feature evaluates an arithmetic expression and multiplies its result by two.

### Syntax

```text
twice(expression)
```

### Example

```text
let x = twice(3 + 4);
```

The expression `3 + 4` evaluates to `7`.

The `twice()` operation multiplies that result by two.

Expected output:

```text
x = 14
```

### Nested Expressions

Nested calls are also supported.

Example:

```text
let x = twice(twice(2));
```

Expected result:

```text
x = 8
```

### Implementation

The extension required changes to the following files:

| File | Extension Change |
|---|---|
| `usilang.bnf