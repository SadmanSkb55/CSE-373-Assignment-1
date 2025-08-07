import time
import matplotlib.pyplot as plt
from dataset import generate_packages, extract_all_data
# ---------- Merge Sort Implementation ----------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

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
# ---------- Sizes and attributes for testing ----------
sizes = [10,20,50,100,250, 500,750,1000,1250,1500,1750,2000,2500,3000,3500,4000,4500,5000,6000,7000,8000,9000,10000]
attributes = ['weights', 'volumes', 'destinations']
all_times = {attr: [] for attr in attributes}

for size in sizes:
    packages = generate_packages(size)
    data = extract_all_data(packages)
    
    for attr in attributes:
        arr = data[attr]

        start = time.time()
        merge_sort(arr)
        end = time.time()
        
        all_times[attr].append(end - start)
    
    print(f"Size: {size} | " + " | ".join(
        f"{attr.capitalize()}: {all_times[attr][-1]:.6f}s" for attr in attributes
    ))
# Plotting
for attr in attributes:
    plt.plot(sizes, all_times[attr], marker='o', label=f'Sort by {attr}')

plt.xlabel('Dataset Size')
plt.ylabel('Execution Time (s)')
plt.title('Merge Sort Performance on Different Attributes')
plt.grid(True)
plt.legend()
plt.show()
