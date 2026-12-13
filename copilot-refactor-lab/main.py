# Refactored: Added early exit optimization to improve performance on sorted/nearly-sorted arrays
def bubble_sort(arr):
    """
    Sort an array in ascending order using the bubble sort algorithm.
    
    This implementation includes early exit optimization - if no swaps occur 
    during a pass, the array is already sorted and the function exits early.
    
    Args:
        arr (list): An unsorted list of comparable elements
        
    Returns:
        list: The sorted array in ascending order
        
    Time Complexity:
        - Best case: O(n) when array is already sorted (with early exit)
        - Average case: O(n²)
        - Worst case: O(n²) when array is reverse sorted
        
    Space Complexity: O(1) - sorts in place
    
    Example:
        >>> bubble_sort([5, 2, 8, 1, 9])
        [1, 2, 5, 8, 9]
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr      

# Simplified: Uses a concise generator expression for better readability
def sum_of_squares(numbers):    
    """
    Calculate the sum of squares of all numbers in a list.
    
    Takes a list of numbers and returns the sum of each number squared.
    Uses a concise generator expression for optimal readability and performance.
    
    Args:
        numbers (list): A list of numeric values (int or float)
        
    Returns:
        int or float: The sum of squares of all numbers
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Example:
        >>> sum_of_squares([1, 2, 3, 4])
        30  # 1² + 2² + 3² + 4² = 1 + 4 + 9 + 16
    """
    return sum(x * x for x in numbers)
    