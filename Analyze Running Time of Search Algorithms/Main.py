import random
import time
from search_algorithms import (
    recursive_binary_search,
    iterative_binary_search,
    sequential_search
)


def print_result(method_name, target, index):
    """Display the result of a search."""
    if index != -1:
        print(f"{method_name}: {target} found at index {index}")
    else:
        print(f"{method_name}: {target} not found")


def test_small_list():
    """Part 1: Test all three search algorithms with a fixed small list."""
    print("\n=== PART 1: Small Fixed List Test ===")

    arr = [3, 5, 8, 12, 14, 18, 21]
    target_present = 12
    target_absent = 9

    print(f"Array: {arr}")

    print(f"\nTesting target {target_present}:")
    print_result(
        "Recursive Binary Search",
        target_present,
        recursive_binary_search(arr, target_present, 0, len(arr) - 1)
    )
    print_result(
        "Iterative Binary Search",
        target_present,
        iterative_binary_search(arr, target_present)
    )
    print_result(
        "Sequential Search",
        target_present,
        sequential_search(arr, target_present)
    )

    print(f"\nTesting target {target_absent}:")
    print_result(
        "Recursive Binary Search",
        target_absent,
        recursive_binary_search(arr, target_absent, 0, len(arr) - 1)
    )
    print_result(
        "Iterative Binary Search",
        target_absent,
        iterative_binary_search(arr, target_absent)
    )
    print_result(
        "Sequential Search",
        target_absent,
        sequential_search(arr, target_absent)
    )


def test_random_numbers():
    """Part 2: Test the algorithms using a random sorted list."""
    print("\n=== PART 2: Random Numbers Test ===")

    arr = sorted(random.sample(range(1, 101), 20))
    target = random.choice(arr)

    print(f"Sorted random array: {arr}")
    print(f"Target: {target}")

    print_result(
        "Recursive Binary Search",
        target,
        recursive_binary_search(arr, target, 0, len(arr) - 1)
    )
    print_result(
        "Iterative Binary Search",
        target,
        iterative_binary_search(arr, target)
    )
    print_result(
        "Sequential Search",
        target,
        sequential_search(arr, target)
    )


def measure_recursive(arr, target):
    """Measure execution time for recursive binary search."""
    start = time.perf_counter()
    recursive_binary_search(arr, target, 0, len(arr) - 1)
    end = time.perf_counter()
    return (end - start) * 1_000_000  # microseconds


def measure_iterative(arr, target):
    """Measure execution time for iterative binary search."""
    start = time.perf_counter()
    iterative_binary_search(arr, target)
    end = time.perf_counter()
    return (end - start) * 1_000_000  # microseconds


def measure_sequential(arr, target):
    """Measure execution time for sequential search."""
    start = time.perf_counter()
    sequential_search(arr, target)
    end = time.perf_counter()
    return (end - start) * 1_000_000  # microseconds


def compare_runtime_growth():
    """Part 3: Compare average runtimes for different input sizes."""
    print("\n=== PART 3: Runtime Growth Comparison ===")

    sizes = [5000, 50000, 100000, 150000, 1000000]

    print(f"\n{'N':<12}{'Recursive BS (µs)':<22}{'Iterative BS (µs)':<22}{'Sequential (µs)':<18}")

    for n in sizes:
        recursive_total = 0
        iterative_total = 0
        sequential_total = 0

        for _ in range(10):
            arr = sorted(random.sample(range(1, n * 3), n))
            target = random.choice(arr)

            recursive_total += measure_recursive(arr, target)
            iterative_total += measure_iterative(arr, target)
            sequential_total += measure_sequential(arr, target)

        recursive_avg = recursive_total / 10
        iterative_avg = iterative_total / 10
        sequential_avg = sequential_total / 10

        print(f"{n:<12}{recursive_avg:<22.2f}{iterative_avg:<22.2f}{sequential_avg:<18.2f}")


def main():
    test_small_list()
    test_random_numbers()
    compare_runtime_growth()


if __name__ == "__main__":
    main()
