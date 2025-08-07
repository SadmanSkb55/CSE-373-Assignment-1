import time
import matplotlib.pyplot as plt
import heapq

# ---------- Import from dataset.py ----------
from dataset import generate_packages, extract_weights, extract_volumes, extract_destinations

# ---------- Sorting Algorithms ----------
# Insertion Sort Implementation
def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr
# Merge Sort Implementation
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
# Merge Helper Function
def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]
# Heap Sort Implementation
def heap_sort(arr):
    arr = arr.copy()
    heapq.heapify(arr)
    return [heapq.heappop(arr) for _ in range(len(arr))]
# Quick Sort Implementation
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    less = [x for x in arr[1:] if x <= pivot]
    more = [x for x in arr[1:] if x > pivot]
    return quick_sort(less) + [pivot] + quick_sort(more)
# ---------- Timer Helper ----------
def measure_time(sort_func, data, repeat=3):
    total = 0
    for _ in range(repeat):
        arr = data.copy()
        start = time.perf_counter()
        sort_func(arr)
        total += (time.perf_counter() - start)
    return total / repeat
# ---------- Experiment Runner ----------
def run_experiments():
    sizes = [10,20,50,100,250, 500,750,1000,1250,1500,1750,2000,2500,3000,3500,4000,4500,5000,6000,7000,8000,9000,10000]
    REPEAT = 3
    sort_funcs = {
        'Insertion Sort': insertion_sort,
        'Merge Sort': merge_sort,
        'Heap Sort': heap_sort,
        'Quick Sort': quick_sort
    }
    attributes = {
        'Weight': extract_weights,
        'Volume': extract_volumes,
        'Destination': extract_destinations
    }
    results = {attr: {algo: [] for algo in sort_funcs} for attr in attributes}
    for size in sizes:
        print(f"\n--- Size: {size} ---")
        packages = generate_packages(size)  # <-- Now from dataset.py

        for attr_name, extractor in attributes.items():
            data = extractor(packages)

            for algo_name, sort_func in sort_funcs.items():
                if algo_name == 'Insertion Sort' and size > 1500: # Insertion sort is inefficient for large sizes(keep it within 2000) for better performance and plotting
                    results[attr_name][algo_name].append(None)
                    continue

                t = measure_time(sort_func, data, REPEAT)
                results[attr_name][algo_name].append(t)
                print(f"{attr_name} | {algo_name}: {t:.6f}s")
    return sizes, results
# ---------- Graph Plotter ----------
def plot_all_results(sizes, results):
    for attr_name, timings in results.items():
        plt.figure(figsize=(10, 6))
        for algo_name, time_list in timings.items():
            clean_sizes = [s for s, t in zip(sizes, time_list) if t is not None]
            clean_times = [t for t in time_list if t is not None]
            plt.plot(clean_sizes, clean_times, marker='o', label=algo_name)

        plt.title(f'{attr_name} Sorting Performance')
        plt.xlabel('Dataset Size')
        plt.ylabel('Average Time (s)')
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.show()
# ---------- Run All ----------
if __name__ == "__main__":
    sizes, results = run_experiments()
    plot_all_results(sizes, results)
