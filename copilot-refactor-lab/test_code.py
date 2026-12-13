import pytest
from main import bubble_sort, sum_of_squares


class TestBubbleSort:
    """Test suite for the bubble_sort function using pytest."""

    def test_unsorted_array(self):
        """Test sorting an unsorted array."""
        assert bubble_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]

    def test_already_sorted_array(self):
        """Test that already sorted array remains sorted (early exit optimization)."""
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted_array(self):
        """Test sorting a reverse sorted array."""
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_single_element(self):
        """Test sorting an array with a single element."""
        assert bubble_sort([42]) == [42]

    def test_empty_array(self):
        """Test sorting an empty array."""
        assert bubble_sort([]) == []

    def test_duplicate_elements(self):
        """Test sorting an array with duplicate elements."""
        assert bubble_sort([3, 1, 3, 1, 2]) == [1, 1, 2, 3, 3]

    def test_negative_numbers(self):
        """Test sorting an array with negative numbers."""
        assert bubble_sort([3, -1, 0, -5, 2]) == [-5, -1, 0, 2, 3]

    def test_two_elements(self):
        """Test sorting an array with two elements."""
        assert bubble_sort([2, 1]) == [1, 2]

    def test_mixed_positive_negative_zero(self):
        """Test sorting an array with mixed positive, negative, and zero values."""
        assert bubble_sort([0, -10, 5, -3, 100]) == [-10, -3, 0, 5, 100]

    @pytest.mark.parametrize("arr,expected", [
        ([1], [1]),
        ([2, 1], [1, 2]),
        ([3, 2, 1], [1, 2, 3]),
        ([5, 5, 5], [5, 5, 5]),
    ])
    def test_bubble_sort_parametrized(self, arr, expected):
        """Parametrized test for bubble_sort with multiple inputs."""
        assert bubble_sort(arr) == expected


class TestSumOfSquares:
    """Test suite for the sum_of_squares function using pytest."""

    def test_basic_sum_of_squares(self):
        """Test basic sum of squares calculation."""
        assert sum_of_squares([1, 2, 3, 4]) == 30  # 1 + 4 + 9 + 16

    def test_single_element(self):
        """Test sum of squares with a single element."""
        assert sum_of_squares([5]) == 25

    def test_zero_in_list(self):
        """Test that zero doesn't affect sum of squares."""
        assert sum_of_squares([0, 1, 2]) == 5  # 0 + 1 + 4

    def test_negative_numbers(self):
        """Test sum of squares with negative numbers."""
        assert sum_of_squares([-1, -2, -3]) == 14  # 1 + 4 + 9

    def test_empty_list(self):
        """Test sum of squares with an empty list."""
        assert sum_of_squares([]) == 0

    def test_large_numbers(self):
        """Test sum of squares with large numbers."""
        assert sum_of_squares([10, 20, 30]) == 1400  # 100 + 400 + 900

    def test_floats(self):
        """Test sum of squares with floating point numbers."""
        result = sum_of_squares([1.5, 2.5])
        assert pytest.approx(result, rel=1e-9) == 8.5  # 2.25 + 6.25

    def test_only_zeros(self):
        """Test sum of squares with only zeros."""
        assert sum_of_squares([0, 0, 0]) == 0

    def test_mixed_int_and_float(self):
        """Test sum of squares with mixed integers and floats."""
        result = sum_of_squares([1, 2.5, 3])
        assert pytest.approx(result, rel=1e-9) == 16.25  # 1 + 6.25 + 9

    @pytest.mark.parametrize("numbers,expected", [
        ([1], 1),
        ([1, 1], 2),
        ([0, 0, 0], 0),
        ([2, 2], 8),
        ([-1, 1], 2),
    ])
    def test_sum_of_squares_parametrized(self, numbers, expected):
        """Parametrized test for sum_of_squares with multiple inputs."""
        assert sum_of_squares(numbers) == expected
