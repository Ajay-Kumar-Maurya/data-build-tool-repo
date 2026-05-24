def binary_search(arr, target):
    """
    Performs binary search on a sorted array.
    Returns the index of target if found, otherwise returns -1.
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Search right half
        else:
            right = mid - 1  # Search left half
    
    return -1  # Target not found


# Example usage
numbers = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
target = 7

result = binary_search(numbers, target)
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")