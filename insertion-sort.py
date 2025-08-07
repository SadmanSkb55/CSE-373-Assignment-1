import time
import matplotlib.pyplot as plt
from dataset import generate_packages, extract_all_data

# ---------- Insertion Sort Implementation ----------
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

# Sizes and attributes for testing
sizes = [10,20,50,100,250, 500,750,1000,1250,1500,1750,2000,2500,3000,3500,4000,4500,5000,6000,7000,8000,9000,10000]
attributes = ['weights', 'volumes', 'destinations']
all_times = {attr: [] for attr in attributes}

for size in sizes:
    packages = generate_packages(size)
    data = extract_all_data(packages)
    
    for attr in attributes:
        arr = data[attr]

        start = time.time()
        insertion_sort(arr)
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
plt.title('Insertion Sort Performance on Different Attributes')
plt.grid(True)
plt.legend()
plt.show()
