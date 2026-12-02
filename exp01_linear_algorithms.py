# Experiment 1: Linear Search, Largest Number and Sum of a List

def linear_search(arr, key):
    """Return the index of key in arr, or -1 if not found."""
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

def find_largest(arr):
    """Return the largest element of arr."""
    largest = arr[0]
    for x in arr[1:]:
        if x > largest:
            largest = x
    return largest

def find_sum(arr):
    """Return the sum of all elements of arr."""
    total = 0
    for x in arr:
        total += x
    return total

data = [41, 18, 56, 9, 73, 27, 35, 12]
print("List:", data)

key = 56
pos = linear_search(data, key)
if pos != -1:
    print(f"Element {key} found at index {pos}")
else:
    print(f"Element {key} not found")

key = 40
pos = linear_search(data, key)
if pos != -1:
    print(f"Element {key} found at index {pos}")
else:
    print(f"Element {key} not found")

print("Largest element:", find_largest(data))
print("Sum of elements:", find_sum(data))
