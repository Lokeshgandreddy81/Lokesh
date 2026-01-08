# TWO POINTERS EXPERT MASTERCLASS

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Two Pointers Core Concepts
- The 5 Essential Patterns
- Time/Space Complexity
- Common Pitfalls

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Opposite Ends
- Pattern 2: Fast & Slow (Floyd's Cycle)
- Pattern 3: Same Direction
- Pattern 4: Sliding Window Variants
- Pattern 5: Three Pointers

## PART 3: ADVANCED TECHNIQUES
- Partitioning
- Merge Operations
- Palindrome Problems

## PART 4: LEETCODE PROBLEMS MAPPED
- Easy (15 problems)
- Medium (20 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING TWO POINTERS

Two Pointers technique involves using two pointers to traverse an array/string:
- Opposite ends: Moving towards each other
- Same direction: Moving at different speeds
- Fast & Slow: For cycle detection
- Partitioning: Separating elements

**Why master this?**

1. Appears in 20%+ of problems
2. O(n) time complexity
3. Often O(1) extra space
4. Elegant solutions

---

# CHAPTER 1: OPPOSITE ENDS PATTERN

## Classic: Two Sum in Sorted Array

**LeetCode 167 (Easy)**

```python
def twoSum(numbers, target):
    """
    Find two numbers that add up to target.
    Array is sorted in ascending order.
    """
    left, right = 0, len(numbers) - 1
    
    while left < right:
        current_sum = numbers[left] + numbers[right]
        
        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed
        elif current_sum < target:
            left += 1  # Need larger sum
        else:
            right -= 1  # Need smaller sum
    
    return []
```

## Valid Palindrome

**LeetCode 125 (Easy)**

```python
def isPalindrome(s):
    """
    Check if string is palindrome (ignoring case, non-alphanumeric).
    """
    left, right = 0, len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True
```

## Container With Most Water

**LeetCode 11 (Medium)**

```python
def maxArea(height):
    """
    Find two lines that together form container with most water.
    """
    left, right = 0, len(height) - 1
    max_area = 0
    
    while left < right:
        width = right - left
        area = width * min(height[left], height[right])
        max_area = max(max_area, area)
        
        # Move pointer with smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_area
```

## 3Sum

**LeetCode 15 (Medium) - CLASSIC**

```python
def threeSum(nums):
    """
    Find all unique triplets that sum to zero.
    """
    nums.sort()
    result = []
    n = len(nums)
    
    for i in range(n - 2):
        # Skip duplicates
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        left, right = i + 1, n - 1
        
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            if current_sum == 0:
                result.append([nums[i], nums[left], nums[right]])
                
                # Skip duplicates
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
            elif current_sum < 0:
                left += 1
            else:
                right -= 1
    
    return result
```

## 4Sum

**LeetCode 18 (Medium)**

```python
def fourSum(nums, target):
    """
    Find all unique quadruplets that sum to target.
    """
    nums.sort()
    result = []
    n = len(nums)
    
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            
            left, right = j + 1, n - 1
            
            while left < right:
                current_sum = nums[i] + nums[j] + nums[left] + nums[right]
                
                if current_sum == target:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    left += 1
                    right -= 1
                elif current_sum < target:
                    left += 1
                else:
                    right -= 1
    
    return result
```

---

# CHAPTER 2: FAST & SLOW POINTERS

## Pattern: Floyd's Cycle Detection

### Linked List Cycle

**LeetCode 141 (Easy)**

```python
def hasCycle(head):
    """
    Detect if linked list has cycle using Floyd's algorithm.
    """
    if not head or not head.next:
        return False
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False
```

### Find Cycle Start

**LeetCode 142 (Medium)**

```python
def detectCycle(head):
    """
    Find node where cycle begins.
    """
    if not head or not head.next:
        return None
    
    # Step 1: Find meeting point
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None  # No cycle
    
    # Step 2: Find cycle start
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow
```

### Find Middle of Linked List

**LeetCode 876 (Easy)**

```python
def middleNode(head):
    """
    Find middle node of linked list.
    """
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow
```

### Remove Nth Node From End

**LeetCode 19 (Medium)**

```python
def removeNthFromEnd(head, n):
    """
    Remove nth node from end of list.
    """
    dummy = ListNode(0)
    dummy.next = head
    
    first = second = dummy
    
    # Move first pointer n+1 steps ahead
    for _ in range(n + 1):
        first = first.next
    
    # Move both until first reaches end
    while first:
        first = first.next
        second = second.next
    
    # Remove node
    second.next = second.next.next
    
    return dummy.next
```

---

# CHAPTER 3: SAME DIRECTION PATTERN

## Remove Duplicates

**LeetCode 26 (Easy) - Remove Duplicates from Sorted Array**

```python
def removeDuplicates(nums):
    """
    Remove duplicates in-place, return new length.
    """
    if not nums:
        return 0
    
    write_ptr = 1
    
    for read_ptr in range(1, len(nums)):
        if nums[read_ptr] != nums[read_ptr - 1]:
            nums[write_ptr] = nums[read_ptr]
            write_ptr += 1
    
    return write_ptr
```

## Move Zeros

**LeetCode 283 (Easy)**

```python
def moveZeroes(nums):
    """
    Move all zeros to end while maintaining relative order.
    """
    write_ptr = 0
    
    # Move all non-zeros to front
    for read_ptr in range(len(nums)):
        if nums[read_ptr] != 0:
            nums[write_ptr] = nums[read_ptr]
            write_ptr += 1
    
    # Fill rest with zeros
    while write_ptr < len(nums):
        nums[write_ptr] = 0
        write_ptr += 1
```

## Remove Element

**LeetCode 27 (Easy)**

```python
def removeElement(nums, val):
    """
    Remove all instances of val in-place.
    """
    write_ptr = 0
    
    for read_ptr in range(len(nums)):
        if nums[read_ptr] != val:
            nums[write_ptr] = nums[read_ptr]
            write_ptr += 1
    
    return write_ptr
```

## Merge Sorted Arrays

**LeetCode 88 (Easy)**

```python
def merge(nums1, m, nums2, n):
    """
    Merge nums2 into nums1 in-place.
    nums1 has enough space.
    """
    # Start from end
    i, j, k = m - 1, n - 1, m + n - 1
    
    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
    
    # Copy remaining from nums2
    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1
```

---

# CHAPTER 4: PARTITIONING PATTERN

## Sort Colors (Dutch National Flag)

**LeetCode 75 (Medium)**

```python
def sortColors(nums):
    """
    Sort array of 0s, 1s, and 2s in-place.
    Use three pointers: low, mid, high
    """
    low = mid = 0
    high = len(nums) - 1
    
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:  # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
```

## Partition Array

**LeetCode 2161 (Medium)**

```python
def pivotArray(nums, pivot):
    """
    Partition array: < pivot, == pivot, > pivot.
    """
    less = []
    equal = []
    greater = []
    
    for num in nums:
        if num < pivot:
            less.append(num)
        elif num == pivot:
            equal.append(num)
        else:
            greater.append(num)
    
    return less + equal + greater
```

---

# CHAPTER 5: THREE POINTERS

## Reverse Words in String

**LeetCode 151 (Medium)**

```python
def reverseWords(s):
    """
    Reverse order of words, trim extra spaces.
    """
    # Split and reverse
    words = s.split()
    return ' '.join(reversed(words))
```

## Trapping Rain Water

**LeetCode 42 (Hard)**

```python
def trap(height):
    """
    Compute trapped rainwater.
    Use two pointers from both ends.
    """
    if not height:
        return 0
    
    left, right = 0, len(height) - 1
    left_max, right_max = 0, 0
    water = 0
    
    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1
    
    return water
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (15 Problems)

1. 125 - Valid Palindrome **
2. 167 - Two Sum II **
3. 141 - Linked List Cycle **
4. 876 - Middle of Linked List **
5. 26 - Remove Duplicates **
6. 27 - Remove Element **
7. 283 - Move Zeroes **
8. 344 - Reverse String **
9. 345 - Reverse Vowels of String **
10. 680 - Valid Palindrome II **
11. 88 - Merge Sorted Array **
12. 350 - Intersection of Two Arrays II **
13. 977 - Squares of a Sorted Array **
14. 844 - Backspace String Compare **
15. 206 - Reverse Linked List **

## Medium (20 Problems)

1. 15 - 3Sum ***
2. 11 - Container With Most Water **
3. 18 - 4Sum **
4. 19 - Remove Nth Node From End **
5. 75 - Sort Colors **
6. 42 - Trapping Rain Water **
7. 142 - Linked List Cycle II **
8. 61 - Rotate List **
9. 143 - Reorder List **
10. 86 - Partition List **
11. 234 - Palindrome Linked List **
12. 148 - Sort List **
13. 328 - Odd Even Linked List **
14. 80 - Remove Duplicates from Sorted Array II **
15. 16 - 3Sum Closest **
16. 259 - 3Sum Smaller **
17. 713 - Subarray Product Less Than K **
18. 977 - Squares of Sorted Array **
19. 344 - Reverse String **
20. 189 - Rotate Array **

## Hard (5 Problems)

1. 42 - Trapping Rain Water **
2. 4 - Median of Two Sorted Arrays ***
3. 25 - Reverse Nodes in k-Group **
4. 992 - Subarrays with K Different Integers **
5. 632 - Smallest Range Covering Elements from K Lists **

---

# TWO POINTERS TEMPLATES

## Template 1: Opposite Ends

```python
def opposite_ends(arr):
    left, right = 0, len(arr) - 1
    
    while left < right:
        # Process arr[left] and arr[right]
        if condition:
            left += 1
        else:
            right -= 1
    
    return result
```

## Template 2: Fast & Slow

```python
def fast_slow(head):
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            # Cycle detected or condition met
            break
    
    return result
```

## Template 3: Same Direction

```python
def same_direction(arr):
    write_ptr = 0
    
    for read_ptr in range(len(arr)):
        if condition(arr[read_ptr]):
            arr[write_ptr] = arr[read_ptr]
            write_ptr += 1
    
    return write_ptr
```

---

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Off-by-One Errors

```python
# WRONG
while left <= right:  # May process same element twice

# CORRECT
while left < right:  # Process until they meet
```

## Pitfall 2: Not Handling Empty Cases

```python
# WRONG
def two_sum(arr, target):
    left, right = 0, len(arr) - 1
    # ...

# CORRECT
def two_sum(arr, target):
    if len(arr) < 2:
        return []
    left, right = 0, len(arr) - 1
    # ...
```

## Pitfall 3: Skipping Duplicates Incorrectly

```python
# WRONG - May skip valid combinations
if nums[i] == nums[i + 1]:
    continue

# CORRECT - Compare with previous processed
if i > 0 and nums[i] == nums[i - 1]:
    continue
```

---

# FINAL MASTERY CHECKLIST

- [ ] Can identify two pointer problems
- [ ] Can code opposite ends pattern
- [ ] Can implement fast-slow for cycles
- [ ] Can handle same direction pointers
- [ ] Can partition arrays correctly
- [ ] Can solve 3Sum/4Sum variants
- [ ] Can avoid off-by-one errors
- [ ] Can handle edge cases
- [ ] Can optimize with two pointers
- [ ] Can teach two pointers to others

---

# END OF TWO POINTERS EXPERT MASTERCLASS

**Total: 40+ Problems | 5 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a TWO POINTERS EXPERT.**
