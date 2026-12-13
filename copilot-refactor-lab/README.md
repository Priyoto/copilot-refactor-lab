# Copilot Refactor Lab

A Python project demonstrating refactored and optimized utility functions.

## Functions

### `bubble_sort(arr)`

A refactored bubble sort implementation with early exit optimization.

**Description:**
Sorts an array in ascending order using the bubble sort algorithm. This implementation has been optimized to exit early when the array is already sorted or becomes sorted during the sorting process.

**Parameters:**
- `arr` (list): An unsorted list of comparable elements

**Returns:**
- (list): The sorted array in ascending order

**Time Complexity:**
- Best case: O(n) - when array is already sorted (with early exit)
- Average case: O(n²)
- Worst case: O(n²) - when array is reverse sorted

**Space Complexity:** O(1) - sorts in place

**Example:**
```python
result = bubble_sort([5, 2, 8, 1, 9])
print(result)  # Output: [1, 2, 5, 8, 9]
```

**Refactoring Notes:**
- ✅ Added early exit optimization using a `swapped` flag
- ✅ Breaks out of outer loop when no swaps occur in a pass
- ✅ Significantly improves performance for sorted/nearly-sorted arrays

---

### `sum_of_squares(numbers)`

Calculates the sum of squares of all numbers in a list.

**Description:**
Takes a list of numbers and returns the sum of each number squared. Uses a concise generator expression for optimal readability and performance.

**Parameters:**
- `numbers` (list): A list of numeric values

**Returns:**
- (int/float): The sum of squares of all numbers

**Time Complexity:** O(n)

**Space Complexity:** O(1)

**Example:**
```python
result = sum_of_squares([1, 2, 3, 4])
print(result)  # Output: 30 (1² + 2² + 3² + 4² = 1 + 4 + 9 + 16)
```

**Simplification Notes:**
- ✅ Uses a concise generator expression `x * x for x in numbers`
- ✅ More Pythonic and readable than loop-based approaches
- ✅ Efficient memory usage with generator evaluation

---

## Project Summary

This lab demonstrates:
- **Performance optimization**: Early exit in bubble sort for better handling of sorted arrays
- **Code simplification**: Using Python's generator expressions for cleaner, more efficient code
- **Code documentation**: Clear comments explaining refactoring improvements

