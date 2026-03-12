from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search
import random

arr = [random.randint(1, 100) for _ in range(20)]
target = random.choice(arr) if random.random() < 0.5 else 999

arr = sorted(arr)

print("Array:", arr)
print("Target:", target)

index = recursive_binary_search(arr, target, 0, len(arr) - 1)
print(f"Recursive Binary Search: {index}")

index = iterative_binary_search(arr, target)
print(f"Iterative Binary Search: {index}")

index = sequential_search(arr, target)
print(f"Sequential Search: {index}")