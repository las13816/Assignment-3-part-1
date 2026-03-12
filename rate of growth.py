import random
import time
from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search

dataSizes = [5000, 50000, 100000, 150000, 1000000]
repeats_per_run = 100  

for N in dataSizes:
    SumRBS = 0
    SumIBS = 0
    SumSeqS = 0

    for _ in range(10):  
        arr = sorted([random.randint(1, 1000000) for _ in range(N)])
        targets = [random.randint(1, 1000000) for _ in range(repeats_per_run)]

        
        start = time.perf_counter()
        for target in targets:
            recursive_binary_search(arr, target, 0, len(arr) - 1)
        elapsed = (time.perf_counter() - start) * 1_000_000  
        SumRBS += elapsed / repeats_per_run  

        
        start = time.perf_counter()
        for target in targets:
            iterative_binary_search(arr, target)
        elapsed = (time.perf_counter() - start) * 1_000_000
        SumIBS += elapsed / repeats_per_run

        
        start = time.perf_counter()
        for target in targets:
            sequential_search(arr, target)
        elapsed = (time.perf_counter() - start) * 1_000_000
        SumSeqS += elapsed / repeats_per_run

    print(f"N = {N}")
    print(f"Average Recursive Binary Search time: {SumRBS / 10:.2f} μs")
    print(f"Average Iterative Binary Search time: {SumIBS / 10:.2f} μs")
    print(f"Average Sequential Search time: {SumSeqS / 10:.2f} μs\n")