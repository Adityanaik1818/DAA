# Experiment 3: Binary Search, Merge Sort and Quick Sort (Divide and Conquer)

def binary_search(arr, low, high, key):
    """Recursive binary search on a sorted list."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, low, mid - 1, key)
    else:
        return binary_search(arr, mid + 1, high, key)

def merge_sort(arr):
    """Sort arr using merge sort and return the sorted list."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def partition(arr, low, high):
    """Lomuto partition using the last element as pivot."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

data = [64, 25, 12, 22, 11, 90, 47]
print("Original list   :", data)

sorted_ms = merge_sort(data)
print("After Merge Sort :", sorted_ms)

qs = data[:]
quick_sort(qs, 0, len(qs) - 1)
print("After Quick Sort :", qs)

key = 47
idx = binary_search(sorted_ms, 0, len(sorted_ms) - 1, key)
print(f"Binary Search: {key} found at index {idx}" if idx != -1
      else f"Binary Search: {key} not found")
key = 30
idx = binary_search(sorted_ms, 0, len(sorted_ms) - 1, key)
print(f"Binary Search: {key} found at index {idx}" if idx != -1
      else f"Binary Search: {key} not found")
