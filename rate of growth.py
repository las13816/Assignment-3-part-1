from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search
import random
import time

dataSize = [5000, 50000, 100000, 150000, 1000000]

for N in dataSize:

    SumRBS = 0
    SumIBS = 0
    SumSeqS = 0

    for _ in range(10):

        arr = sorted([random.randint(1, 1000000) for _ in range(N)])
        target = random.randint(1, 1000000)

        # Recursive 
        start = time.perf_counter()
        recursive_binary_search(arr, target, 0, len(arr) - 1)
        SumRBS += (time.perf_counter() - start) * 1_000_000

        # Iterative 
        start = time.perf_counter()
        iterative_binary_search(arr, target)
        SumIBS += (time.perf_counter() - start) * 1_000_000

        # Sequential
        start = time.perf_counter()
        sequential_search(arr, target)
        SumSeqS += (time.perf_counter() - start) * 1_000_000

    print(f"\nN = {N}")
    print(f"Average Recursive Binary Search time: {SumRBS / 10:.2f} μs")
    print(f"Average Iterative Binary Search time: {SumIBS / 10:.2f} μs")
    print(f"Average Sequential Search time: {SumSeqS / 10:.2f} μs")