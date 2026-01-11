# BINARY SEARCH EXPERT MASTERCLASS

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Binary Search Core Concepts
- The 3 Essential Patterns
- Template & Variations
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Basic Binary Search
- Pattern 2: Search in Rotated Arrays
- Pattern 3: Binary Search on Answer Space

## PART 3: ADVANCED TECHNIQUES
- Search in 2D Matrix
- Find Boundary Conditions
- Search in Infinite Arrays

## PART 4: LEETCODE PROBLEMS MAPPED
- Easy (10 problems)
- Medium (20 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING BINARY SEARCH

Binary Search is not just about finding an element—it's about:
- Eliminating half the search space each iteration
- O(log n) time complexity
- Applying to sorted arrays AND answer spaces
- Pattern recognition for optimization problems

**Why master this?**

1. Appears in 15%+ of problems
2. Foundation for advanced algorithms
3. Interview favorite (tests logical thinking)
4. Powerful for optimization problems

**Key Insight:** Binary search can be applied to ANY monotonic function, not just arrays!

---

# CHAPTER 1: BASIC BINARY SEARCH TEMPLATE

## Classic Binary Search

```python
def binary_search(arr, target):
    """
    Find target in sorted array.
    Returns index if found, -1 otherwise.
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
```

## Search for Insert Position

**LeetCode 35 (Easy)**

```python
def searchInsert(nums, target):
    """
    Find index where target should be inserted.
    """
    left, right = 0, len(nums)
    
    while left < right:
        mid = left + (right - left) // 2
        
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    
    return left
```

## Find First/Last Occurrence

**LeetCode 34 (Medium) - Find First and Last Position**

```python
def searchRange(nums, target):
    """
    Find first and last position of target.
    """
    def find_first():
        left, right = 0, len(nums)
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left if left < len(nums) and nums[left] == target else -1
    
    def find_last():
        left, right = 0, len(nums)
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] <= target:
                left = mid + 1
            else:
                right = mid
        return left - 1 if left > 0 and nums[left - 1] == target else -1
    
    first = find_first()
    if first == -1:
        return [-1, -1]
    return [first, find_last()]
```

---

# CHAPTER 2: SEARCH IN ROTATED SORTED ARRAY

## Pattern: One Side is Always Sorted

**LeetCode 33 (Medium) - Search in Rotated Sorted Array**

```python
def search(nums, target):
    """
    Search in rotated sorted array (no duplicates).
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        
        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1
```

## Search in Rotated with Duplicates

**LeetCode 81 (Medium)**

```python
def search_rotated_duplicates(nums, target):
    """
    Search in rotated sorted array with duplicates.
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return True
        
        # Handle duplicates
        if nums[left] == nums[mid] == nums[right]:
            left += 1
            right -= 1
        # Left half sorted
        elif nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return False
```

## Find Minimum in Rotated Array

**LeetCode 153 (Medium)**

```python
def findMin(nums):
    """
    Find minimum element in rotated sorted array.
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        # Right half is unsorted (contains minimum)
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    
    return nums[left]
```

---

# CHAPTER 3: BINARY SEARCH ON ANSWER SPACE

## Pattern: When Answer is in a Range

**Key Insight:** Binary search on the ANSWER space, not the array!

### Koko Eating Bananas

**LeetCode 875 (Medium)**

```python
def minEatingSpeed(piles, h):
    """
    Find minimum eating speed to finish all piles in h hours.
    Binary search on speed [1, max(piles)]
    """
    def can_finish(speed):
        hours = 0
        for pile in piles:
            hours += (pile + speed - 1) // speed  # Ceiling division
        return hours <= h
    
    left, right = 1, max(piles)
    
    while left < right:
        mid = left + (right - left) // 2
        
        if can_finish(mid):
            right = mid  # Try smaller speed
        else:
            left = mid + 1  # Need faster
    
    return left
```

### Split Array Largest Sum

**LeetCode 410 (Hard)**

```python
def splitArray(nums, m):
    """
    Split array into m subarrays, minimize largest sum.
    Binary search on the maximum sum.
    """
    def can_split(max_sum):
        count = 1
        current_sum = 0
        
        for num in nums:
            if current_sum + num > max_sum:
                count += 1
                current_sum = num
                if count > m:
                    return False
            else:
                current_sum += num
        return True
    
    left, right = max(nums), sum(nums)
    
    while left < right:
        mid = left + (right - left) // 2
        
        if can_split(mid):
            right = mid
        else:
            left = mid + 1
    
    return left
```

### Capacity To Ship Packages

**LeetCode 1011 (Medium)**

```python
def shipWithinDays(weights, days):
    """
    Find minimum ship capacity to ship all packages in given days.
    """
    def can_ship(capacity):
        days_needed = 1
        current_weight = 0
        
        for weight in weights:
            if current_weight + weight > capacity:
                days_needed += 1
                current_weight = weight
            else:
                current_weight += weight
        return days_needed <= days
    
    left, right = max(weights), sum(weights)
    
    while left < right:
        mid = left + (right - left) // 2
        
        if can_ship(mid):
            right = mid
        else:
            left = mid + 1
    
    return left
```

---

# CHAPTER 4: SEARCH IN 2D MATRIX

## Search in Sorted 2D Matrix

**LeetCode 74 (Medium)**

```python
def searchMatrix(matrix, target):
    """
    Search in sorted 2D matrix (each row sorted, first element of row > last of previous).
    """
    if not matrix or not matrix[0]:
        return False
    
    m, n = len(matrix), len(matrix[0])
    left, right = 0, m * n - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        row, col = mid // n, mid % n
        
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return False
```

## Search in Sorted Matrix (Rows & Cols Sorted)

**LeetCode 240 (Medium)**

```python
def searchMatrix_2(matrix, target):
    """
    Search in matrix where each row and column is sorted.
    Start from top-right corner.
    """
    if not matrix or not matrix[0]:
        return False
    
    row, col = 0, len(matrix[0]) - 1
    
    while row < len(matrix) and col >= 0:
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] < target:
            row += 1  # Move down
        else:
            col -= 1  # Move left
    
    return False
```

---

# CHAPTER 5: FIND BOUNDARY CONDITIONS

## Find Peak Element

**LeetCode 162 (Medium)**

```python
def findPeakElement(nums):
    """
    Find any peak element (greater than neighbors).
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        if nums[mid] > nums[mid + 1]:
            # Peak is on the left (including mid)
            right = mid
        else:
            # Peak is on the right
            left = mid + 1
    
    return left
```

## Find Peak in 2D

**Advanced Problem**

```python
def findPeak2D(matrix):
    """
    Find peak in 2D matrix (greater than all neighbors).
    """
    def max_in_col(col):
        max_val = float('-inf')
        max_row = 0
        for row in range(len(matrix)):
            if matrix[row][col] > max_val:
                max_val = matrix[row][col]
                max_row = row
        return max_row
    
    left, right = 0, len(matrix[0]) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        max_row = max_in_col(mid)
        
        if mid == 0 or matrix[max_row][mid] > matrix[max_row][mid - 1]:
            if mid == len(matrix[0]) - 1 or matrix[max_row][mid] > matrix[max_row][mid + 1]:
                return [max_row, mid]
            else:
                left = mid + 1
        else:
            right = mid - 1
    
    return [max_in_col(left), left]
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (10 Problems)

1. 704 - Binary Search ***
2. 35 - Search Insert Position **
3. 278 - First Bad Version **
4. 367 - Valid Perfect Square **
5. 69 - Sqrt(x) **
6. 374 - Guess Number Higher or Lower **
7. 441 - Arranging Coins **
8. 852 - Peak Index in a Mountain Array **
9. 744 - Find Smallest Letter Greater Than Target **
10. 1351 - Count Negative Numbers in a Sorted Matrix *

## Medium (20 Problems)

1. 34 - Find First and Last Position **
2. 33 - Search in Rotated Sorted Array ***
3. 81 - Search in Rotated Sorted Array II **
4. 153 - Find Minimum in Rotated Sorted Array **
5. 162 - Find Peak Element **
6. 74 - Search a 2D Matrix **
7. 240 - Search a 2D Matrix II **
8. 875 - Koko Eating Bananas **
9. 1011 - Capacity To Ship Packages **
10. 410 - Split Array Largest Sum **
11. 378 - Kth Smallest Element in a Sorted Matrix **
12. 658 - Find K Closest Elements **
13. 50 - Pow(x, n) **
14. 287 - Find the Duplicate Number **
15. 4 - Median of Two Sorted Arrays ***
16. 33 - Search in Rotated Sorted Array (repeat)
17. 153 - Find Minimum in Rotated Sorted Array (repeat)
18. 162 - Find Peak Element (repeat)
19. 875 - Koko Eating Bananas (repeat)
20. 410 - Split Array Largest Sum (repeat)

## Hard (5 Problems)

1. 4 - Median of Two Sorted Arrays ***
2. 410 - Split Array Largest Sum **
3. 668 - Kth Smallest Number in Multiplication Table **
4. 719 - Find K-th Smallest Pair Distance **
5. 786 - K-th Smallest Prime Fraction **

---

# BINARY SEARCH TEMPLATES

## Template 1: Basic Search

```python
# Find exact match
def binary_search_exact(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

## Template 2: Find First True

```python
# Find first position where condition is true
def find_first_true(arr):
    left, right = 0, len(arr)
    while left < right:
        mid = left + (right - left) // 2
        if condition(arr[mid]):  # True
            right = mid  # Try smaller
        else:
            left = mid + 1  # Try larger
    return left
```

## Template 3: Find Last True

```python
# Find last position where condition is true
def find_last_true(arr):
    left, right = 0, len(arr)
    while left < right:
        mid = left + (right - left) // 2
        if condition(arr[mid]):  # True
            left = mid + 1  # Try larger
        else:
            right = mid  # Try smaller
    return left - 1
```

---

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Integer Overflow

```python
# WRONG
mid = (left + right) // 2  # Can overflow for large numbers

# CORRECT
mid = left + (right - left) // 2  # Safe
```

## Pitfall 2: Off-by-One in Bounds

```python
# WRONG - Missing edge case
def search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        # ...

# CORRECT - Handle empty array
def search(arr, target):
    if not arr:
        return -1
    left, right = 0, len(arr) - 1
    # ...
```

## Pitfall 3: Infinite Loop

```python
# WRONG - Not updating bounds correctly
while left < right:
    mid = (left + right) // 2
    if condition(mid):
        right = mid  # Same if left == mid
    # Can cause infinite loop if left = mid

# CORRECT - Always make progress
while left < right:
    mid = left + (right - left) // 2
    if condition(mid):
        right = mid
    else:
        left = mid + 1  # Always increment
```

---

# ADVANCED TECHNIQUES

## Technique 1: Binary Search on Answer Space

```python
# Pattern: When you need to find minimum/maximum value
def binary_search_answer_space():
    # 1. Identify the answer range [min_val, max_val]
    left, right = min_val, max_val
    
    # 2. Define a predicate function
    def can_achieve(value):
        # Check if value is achievable
        return True or False
    
    # 3. Binary search
    while left < right:
        mid = left + (right - left) // 2
        if can_achieve(mid):
            right = mid  # Try smaller
        else:
            left = mid + 1  # Need larger
    
    return left
```

## Technique 2: Ternary Search (Unimodal Functions)

```python
def ternary_search(left, right, func):
    """
    Find maximum of unimodal function.
    """
    while right - left > 2:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        
        if func(mid1) < func(mid2):
            left = mid1
        else:
            right = mid2
    
    return max(range(left, right + 1), key=func)
```

---

# FINAL MASTERY CHECKLIST

- [ ] Can identify binary search problems
- [ ] Can code basic binary search in 1 minute
- [ ] Can handle rotated arrays
- [ ] Can apply binary search to answer space
- [ ] Can find first/last occurrence
- [ ] Can search in 2D matrices
- [ ] Can handle duplicates correctly
- [ ] Can avoid infinite loops
- [ ] Can solve optimization problems with binary search
- [ ] Can teach binary search to others

---

# END OF BINARY SEARCH EXPERT MASTERCLASS

**Total: 35+ Problems | 3 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a BINARY SEARCH EXPERT.**
