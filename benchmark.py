"""
CS379 Final Project
USILang Performance Benchmarks

Measures:
1. Lexer
2. Parser
3. Evaluator
4. GCHeap
5. Channels
"""

from time import perf_counter

from lexer import tokenize
from parser import parse
from parameters import evaluate
from symtable import Environment

from gc_heap import GCHeap
from channels import Channel, producer_consumer_driver


SOURCE = (
    "let x = twice((3 + 4) * (8 - 7));\n"
    "let groups = 3;\n"
    "let attendees = 2 + groups * 4;\n"
    "attendees = attendees + twice((5 - 3) * 2);\n"
)

ITERATIONS = 10000


def benchmark(label, operation):
    """Measure an operation repeated ITERATIONS times."""

    start = perf_counter()

    for _ in range(ITERATIONS):
        operation()

    elapsed = perf_counter() - start

    average_ms = (elapsed / ITERATIONS) * 1000

    print(label)
    print(f"  Total time: {elapsed:.6f} seconds")
    print(f"  Average:    {average_ms:.6f} ms per operation")
    print()


def benchmark_gc_heap():
    """Measure allocation and release of heap objects."""

    heap = GCHeap()

    start = perf_counter()

    # Allocate 10,000 objects.
    handles = []

    for i in range(ITERATIONS):
        handle = heap.allocate(i)
        handles.append(handle)

    peak_live = heap.live_count()

    # Release every allocated object.
    for handle in handles:
        heap.decref(handle)

    elapsed = perf_counter() - start

    assert peak_live == ITERATIONS
    assert heap.live_count() == 0

    average_ms = (elapsed / ITERATIONS) * 1000

    print("4. GCHeap")
    print(f"  Objects allocated: {ITERATIONS}")
    print(f"  Peak live objects: {peak_live}")
    print(f"  Total time:        {elapsed:.6f} seconds")
    print(f"  Average:           {average_ms:.6f} ms per allocation/release pair")
    print(f"  Final live count:  {heap.live_count()}")
    print()


def benchmark_channels():
    """Measure producer-consumer channel throughput."""

    heap = GCHeap()

    # Transfer 1,000 values.
    values = list(range(1000))

    # A bounded channel with capacity 1.
    channel = Channel(capacity=1, heap=heap)

    start = perf_counter()

    delivered = producer_consumer_driver(
        heap,
        values,
        channel,
        num_consumers=5
    )

    elapsed = perf_counter() - start

    # Verify successful delivery.
    assert len(delivered) == len(values)

    received_values = [value for handle, value in delivered]

    assert sorted(received_values) == values
    assert heap.live_count() == 0

    throughput = len(values) / elapsed

    print("5. Channels")
    print(f"  Values transferred: {len(values)}")
    print("  Consumers:          5")
    print("  Channel capacity:   1")
    print(f"  Total time:         {elapsed:.6f} seconds")
    print(f"  Throughput:         {throughput:.2f} values/second")
    print(f"  Final live count:   {heap.live_count()}")
    print()


def main():

    print("CS379 USILang Performance Benchmarks")
    print(f"Iterations per benchmark: {ITERATIONS}")
    print()

    # Prepare data outside the timed sections.
    tokens = tokenize(SOURCE)
    tree = parse(tokens)
    expression = tree.statements[0].expr

    # Verify evaluation result.
    assert evaluate(expression, Environment()) == 14

    # Benchmark 1: Lexer
    benchmark(
        "1. Lexer",
        lambda: tokenize(SOURCE)
    )

    # Benchmark 2: Parser
    benchmark(
        "2. Parser",
        lambda: parse(tokens)
    )

    # Benchmark 3: Evaluator
    benchmark(
        "3. Evaluator",
        lambda: evaluate(expression, Environment())
    )

    # Benchmark 4: Garbage Collector
    benchmark_gc_heap()

    # Benchmark 5: Channels
    benchmark_channels()

    print("ALL BENCHMARKS COMPLETED")


if __name__ == "__main__":
    main()