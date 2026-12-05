# CS 379 Final Project — Build Your Programming Language

## USILang Interpreter

- **Course:** CS 379 — Programming Languages
- **Semester:** Fall 2026
- **Language:** Python 3.14.3
- **Repository:** https://github.com/dmchiru/Lab10-Channels

## 1. Project Overview

This project integrates the programming language concepts developed throughout PA1–PA10 into one repository.

USILang is a small educational programming language that supports variable declarations, assignments, arithmetic expressions, and semantic checking.

The project also includes an additional language feature called `twice(expr)`, which evaluates an arithmetic expression and multiplies the result by two.

The main interpreter connects lexical analysis, parsing, semantic checking, and expression evaluation. Additional modules demonstrate scope resolution, activation records, parameter passing, dynamic dispatch, garbage collection, and channels.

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

## 3. Architecture

The main USILang execution pipeline is:

```text
             Source Program (.txt)
                      |
                      v
               Lexer (lexer.py)
                      |
                      v
                Token Stream
                      |
                      v
               Parser (parser.py)
                      |
                      v
            Abstract Syntax Tree
                      |
                      v
         Semantic Checker (symtable.py)
                      |
                      v
          Evaluator (parameters.py)
                      |
                      v
              Runtime Environment
                      |
                      v
                 Final Result
```

The command-line runner is implemented in `run_event.py`.

Runtime variable values are stored using `Cell` objects. Semantic checking is performed before execution.

### Additional Programming Language Components

| PA | Component | File |
|---|---|---|
| PA1 | USILang Grammar | `usilang.bnf` |
| PA2 | Lexer | `lexer.py` |
| PA3 | Parser | `parser.py` |
| PA4 | Symbol Table | `symtable.py` |
| PA5 | Scope Resolver | `scope_resolver.py` |
| PA6 | Activation Records | `frames.py` |
| PA7 | Parameter Simulator | `parameters.py` |
| PA8 | VTable Dispatcher | `dispatcher.py` |
| PA9 | Garbage Collector | `gc_heap.py` |
| PA10 | Channels | `channels.py` |

The PA5–PA10 components retain their individual educational APIs and tests. They are included in the integrated repository but are not all exposed as source-language statements in the command-line interpreter.

## 4. Installation and Requirements

The project uses Python 3.14.3 and Python standard-library modules.

To run the project:

1. Clone or download the repository.
2. Open a terminal in the repository directory.
3. Run the example programs and tests using Python.

No third-party Python packages are required for the included interpreter and test scripts.

## 5. Running USILang Programs

Run the main example:

```bash
python run_event.py examples/event.txt
```

Expected output:

```text
attendees = 15
```

Run the example with five groups:

```bash
python run_event.py examples/event_five.txt
```

Expected output:

```text
attendees = 23
```

Run the language extension example:

```bash
python run_event.py examples/twice_example.txt
```

Expected output:

```text
x = 14
```

## 6. Language Extension: twice(expr)

### Description

The new `twice(expr)` feature evaluates an arithmetic expression and multiplies its result by two.

### Syntax

```text
twice(expression)
```

### Example

```text
let x = twice(3 + 4);
```

The expression `3 + 4` evaluates to `7`. The `twice()` operation then multiplies the result by two.

Expected output:

```text
x = 14
```

Nested expressions are also supported:

```text
let x = twice(twice(2));
```

Expected result:

```text
x = 8
```

### Implementation

The feature required changes to:

- `usilang.bnf`: Grammar extension
- `lexer.py`: Recognition of the `TWICE` token
- `parser.py`: New `Twice` AST node and parsing logic
- `symtable.py`: Semantic checking of the nested expression
- `parameters.py`: Evaluation of the `Twice` AST node

### Extension Tests

The file `test_extended_parser.py` includes three positive tests and two negative tests.

Positive cases verify simple expressions, arithmetic expressions, and nested `twice()` calls.

Negative cases verify that missing expressions and missing closing parentheses are rejected.

Run:

```bash
python test_extended_parser.py
```

Verified result:

```text
Ran 5 tests

OK
```

## 7. Error Handling and Negative Tests

USILang detects lexical, syntax, semantic, and runtime errors.

The file `test_negative_cases.py` checks:

- Invalid tokens
- Invalid syntax
- Undeclared variables
- Duplicate variable declarations
- Division by zero
- Empty `twice()` expressions
- Missing parentheses in `twice()`
- Incorrect function argument counts
- Calls to undefined methods

It also includes positive cases to verify that valid programs still execute successfully.

Run:

```bash
python test_negative_cases.py
```

Verified result:

```text
Ran 11 tests

OK
```

Invalid command-line programs return a nonzero exit code.

Wrong-arity calls and undefined-method cases are tested through the existing PA7 and PA8 Python APIs.

## 8. Original Assignment Tests

The original PA1–PA10 tests were executed after integration.

| Assignment | Verification |
|---|---|
| PA1 — Grammar | `ALL CHECKS PASSED -- PA01` |
| PA2 — Lexer | `ALL CHECKS PASSED -- PA02` |
| PA3 — Parser | `ALL CHECKS PASSED -- PA03` |
| PA4 — Symbol Table | `ALL CHECKS PASSED -- PA04` |
| PA5 — Scope Resolver | `ALL CHECKS PASSED -- PA05` |
| PA6 — Activation Records | `ACTIVATION_RECORD_VERIFIED` |
| PA7 — Parameters | `PARAMETER_BINDING_VERIFIED` |
| PA8 — Dispatcher | `VTABLE_DISPATCH_VERIFIED` |
| PA9 — Garbage Collector | `GC_HEAP_VERIFIED` |
| PA10 — Channels | `CHANNEL_SYNC_VERIFIED` |

### Running the Original Tests

```bash
python validate_bnf.py usilang.bnf
python test_lexer.py
python test_parser.py
python test_symtable.py
python test_scope_resolver.py
python test_frames.py
python test_parameters.py
python test_dispatcher.py
python test_gc.py
python test_channels.py
```

Some original assignment scripts request a USI username before displaying their final verification message.

The PA9 tests also demonstrate a known limitation of reference counting: cyclic references cannot be reclaimed by reference counting alone.

## 9. Performance Benchmarks

Performance was measured using Python's `perf_counter()` function.

**Python version:** 3.14.3

The measurements were collected on December 5, 2026.

The Lexer and Parser benchmarks processed a multi-statement USILang program containing arithmetic expressions, assignments, variables, and `twice()`.

The Evaluator benchmark measured the first expression from that program.

### Benchmark Results

| Component | Total Time | Average / Throughput |
|---|---:|---:|
| Lexer | 0.353107 s | 0.035311 ms/operation |
| Parser | 0.119545 s | 0.011955 ms/operation |
| Evaluator | 0.015477 s | 0.001548 ms/operation |
| GCHeap | 0.002927 s | 0.000293 ms/allocation-release pair |
| Channels | 0.044250 s | 22,598.97 values/second |

Lexer, Parser, and Evaluator were each measured over 10,000 iterations.

### Garbage Collection Benchmark

The GCHeap benchmark allocated and released 10,000 objects.

Results:

```text
Objects allocated: 10000
Peak live objects: 10000
Final live count: 0
```

### Channels Benchmark

The Channels benchmark transferred 1,000 values using five consumer threads and a channel capacity of one.

Results:

```text
Values transferred: 1000
Consumers: 5
Channel capacity: 1
Throughput: 22598.97 values/second
Final live count: 0
```

These are measurements from one local execution and may vary between computers or runs.

### Running the Benchmarks

```bash
python benchmark.py
```

The recorded results are also saved in:

```text
benchmark_results.txt
```

## 10. AI Usage Note

ChatGPT was used as an educational development assistant during the final project.

Assistance included planning the `twice(expr)` extension, discussing implementation changes, preparing test cases, troubleshooting errors, organizing benchmarks, and drafting documentation.

The code was edited in Visual Studio Code, and the tests and benchmarks were executed locally. Results reported in this README are based on actual terminal output.

## 11. Repository and Submission

GitHub repository:

https://github.com/dmchiru/Lab10-Channels

Branch:

```text
main
```

To identify the exact commit being submitted:

```bash
git rev-parse HEAD
```

The final commit SHA should be included with the repository link in the Blackboard submission.

## 12. Conclusion

The final project integrates the programming language assignments developed throughout the semester.

The USILang interpreter successfully executes arithmetic programs from source files, performs semantic checking, and supports the new `twice(expr)` feature.

The original PA1–PA10 verification scripts passed, the additional extension and negative tests passed, and performance measurements were collected for Lexer, Parser, Evaluator, GCHeap, and Channels.