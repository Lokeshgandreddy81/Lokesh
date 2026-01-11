# SLIDING WINDOW EXPERT MASTERCLASS

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Sliding Window Core Concepts
- The 7 Essential Patterns
- Fixed vs Variable Window
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Fixed-Size Window
- Pattern 2: Variable-Size Window
- Pattern 3: Longest Substring Without Repeats
- Pattern 4: Minimum Window Substring
- Pattern 5: Subarray with Constraints
- Pattern 6: Count Valid Windows
- Pattern 7: Character Replacement

## PART 3: ADVANCED TECHNIQUES
- Two-Pointer Optimization
- Hash Map Tracking
- Monotonic Deque

## PART 4: LEETCODE PROBLEMS MAPPED
- Easy (10 problems)
- Medium (25 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING SLIDING WINDOW

Sliding Window is a technique for solving subarray/substring problems:
- Maintain a window that slides through the array
- Expand or contract based on conditions
- O(n) time complexity typically
- Efficient for contiguous subarray problems

**Why master this?**

1. Appears in 15%+ of problems
2. Optimal for substring/subarray problems
3. Interview favorite
4. Foundation for advanced algorithms

---

# CHAPTER 1: FIXED-SIZE WINDOW

## Maximum Sum Subarray of Size K

**Classic Problem**

```python
def maxSumSubarray(nums, k):
    """
    Find maximum sum of subarray with fixed size k.
    """
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

## Average of Subarrays of Size K

**LeetCode 643 (Easy)**

```python
def findMaxAverage(nums, k):
    """
    Find maximum average of subarray with size k.
    """
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum / k
```

## Maximum of All Subarrays of Size K

**LeetCode 239 (Hard)**

```python
def maxSlidingWindow(nums, k):
    """
    Find maximum of each sliding window of size k.
    Use monotonic deque.
    """
    from collections import deque
    
    dq = deque()  # Store indices
    result = []
    
    for i in range(len(nums)):
        # Remove indices outside window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Remove smaller elements (maintain decreasing order)
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # Add to result when window is full
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result
```

---

# CHAPTER 2: VARIABLE-SIZE WINDOW

## Longest Substring Without Repeating Characters

**LeetCode 3 (Medium) - CLASSIC**

```python
def lengthOfLongestSubstring(s):
    """
    Find length of longest substring without repeating characters.
    """
    char_map = {}
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # If character seen and in current window
        if s[right] in char_map and char_map[s[right]] >= left:
            left = char_map[s[right]] + 1
        
        char_map[s[right]] = right
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

## Longest Substring with At Most K Distinct Characters

**LeetCode 340 (Medium)**

```python
def lengthOfLongestSubstringKDistinct(s, k):
    """
    Find longest substring with at most k distinct characters.
    """
    char_map = {}
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char_map[s[right]] = char_map.get(s[right], 0) + 1
        
        # Shrink window if more than k distinct
        while len(char_map) > k:
            char_map[s[left]] -= 1
            if char_map[s[left]] == 0:
                del char_map[s[left]]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

## Minimum Window Substring

**LeetCode 76 (Hard) - CLASSIC**

```python
def minWindow(s, t):
    """
    Find minimum window in s that contains all characters in t.
    """
    from collections import Counter
    
    if not s or not t:
        return ""
    
    dict_t = Counter(t)
    required = len(dict_t)
    
    left, right = 0, 0
    formed = 0
    window_counts = {}
    
    ans = float('inf'), None, None
    
    while right < len(s):
        char = s[right]
        window_counts[char] = window_counts.get(char, 0) + 1
        
        if char in dict_t and window_counts[char] == dict_t[char]:
            formed += 1
        
        while left <= right and formed == required:
            char = s[left]
            
            if right - left + 1 < ans[0]:
                ans = (right - left + 1, left, right)
            
            window_counts[char] -= 1
            if char in dict_t and window_counts[char] < dict_t[char]:
                formed -= 1
            
            left += 1
        
        right += 1
    
    return "" if ans[0] == float('inf') else s[ans[1]:ans[2] + 1]
```

---

# CHAPTER 3: SUBARRAY WITH CONSTRAINTS

## Subarray Sum Equals K

**LeetCode 560 (Medium)**

```python
def subarraySum(nums, k):
    """
    Count subarrays with sum exactly k.
    Uses prefix sum + hash map.
    """
    count = 0
    prefix_sum = {0: 1}
    current_sum = 0
    
    for num in nums:
        current_sum += num
        
        if current_sum - k in prefix_sum:
            count += prefix_sum[current_sum - k]
        
        prefix_sum[current_sum] = prefix_sum.get(current_sum, 0) + 1
    
    return count
```

## Subarray Product Less Than K

**LeetCode 713 (Medium)**

```python
def numSubarrayProductLessThanK(nums, k):
    """
    Count subarrays with product less than k.
    """
    if k <= 1:
        return 0
    
    product = 1
    left = 0
    count = 0
    
    for right in range(len(nums)):
        product *= nums[right]
        
        while product >= k:
            product //= nums[left]
            left += 1
        
        count += right - left + 1
    
    return count
```

## Longest Subarray with Sum K

```python
def longestSubarraySumK(nums, k):
    """
    Find longest subarray with sum k.
    """
    prefix_sum = {0: -1}
    current_sum = 0
    max_length = 0
    
    for i, num in enumerate(nums):
        current_sum += num
        
        if current_sum - k in prefix_sum:
            max_length = max(max_length, i - prefix_sum[current_sum - k])
        
        if current_sum not in prefix_sum:
            prefix_sum[current_sum] = i
    
    return max_length
```

---

# CHAPTER 4: CHARACTER REPLACEMENT

## Longest Repeating Character Replacement

**LeetCode 424 (Medium)**

```python
def characterReplacement(s, k):
    """
    Find longest substring with same character after k replacements.
    """
    char_count = {}
    max_count = 0
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char_count[s[right]] = char_count.get(s[right], 0) + 1
        max_count = max(max_count, char_count[s[right]])
        
        # If window size - max_count > k, shrink window
        if (right - left + 1) - max_count > k:
            char_count[s[left]] -= 1
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

## Max Consecutive Ones III

**LeetCode 1004 (Medium)**

```python
def longestOnes(nums, k):
    """
    Find longest subarray with at most k zeros.
    """
    left = 0
    zero_count = 0
    max_length = 0
    
    for right in range(len(nums)):
        if nums[right] == 0:
            zero_count += 1
        
        while zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

---

# CHAPTER 5: COUNT VALID WINDOWS

## Count Number of Nice Subarrays

**LeetCode 1248 (Medium)**

```python
def numberOfSubarrays(nums, k):
    """
    Count subarrays with exactly k odd numbers.
    """
    def atMost(k):
        count = 0
        left = 0
        odd_count = 0
        
        for right in range(len(nums)):
            if nums[right] % 2 == 1:
                odd_count += 1
            
            while odd_count > k:
                if nums[left] % 2 == 1:
                    odd_count -= 1
                left += 1
            
            count += right - left + 1
        
        return count
    
    return atMost(k) - atMost(k - 1)
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (10 Problems)

1. 643 - Maximum Average Subarray I **
2. 209 - Minimum Size Subarray Sum **
3. 485 - Max Consecutive Ones **
4. 487 - Max Consecutive Ones II **
5. 1004 - Max Consecutive Ones III **
6. 1456 - Maximum Number of Vowels in Substring **
7. 1658 - Minimum Operations to Reduce X to Zero **
8. 1876 - Substrings of Size Three with Distinct Characters **
9. 1984 - Minimum Difference Between Highest and Lowest **
10. 2090 - K Radius Subarray Averages **

## Medium (25 Problems)

1. 3 - Longest Substring Without Repeating Characters ***
2. 76 - Minimum Window Substring ***
3. 239 - Sliding Window Maximum **
4. 340 - Longest Substring with At Most K Distinct **
5. 424 - Longest Repeating Character Replacement **
6. 567 - Permutation in String **
7. 713 - Subarray Product Less Than K **
8. 930 - Binary Subarrays With Sum **
9. 992 - Subarrays with K Different Integers **
10. 1004 - Max Consecutive Ones III **
11. 1248 - Count Number of Nice Subarrays **
12. 209 - Minimum Size Subarray Sum **
13. 438 - Find All Anagrams in String **
14. 904 - Fruit Into Baskets **
15. 159 - Longest Substring with At Most Two Distinct **
16. 487 - Max Consecutive Ones II **
17. 1208 - Get Equal Substrings Within Budget **
18. 1358 - Number of Substrings Containing All Three Characters **
19. 1423 - Maximum Points You Can Obtain from Cards **
20. 1456 - Maximum Number of Vowels in Substring **
21. 1493 - Longest Subarray of 1's After Deleting One Element **
22. 1658 - Minimum Operations to Reduce X to Zero **
23. 1838 - Frequency of the Most Frequent Element **
24. 1876 - Substrings of Size Three with Distinct Characters **
25. 2090 - K Radius Subarray Averages **

## Hard (5 Problems)

1. 239 - Sliding Window Maximum **
2. 76 - Minimum Window Substring **
3. 992 - Subarrays with K Different Integers **
4. 727 - Minimum Window Subsequence **
5. 862 - Shortest Subarray with Sum at Least K **

---

# SLIDING WINDOW TEMPLATES

## Template 1: Fixed Window

```python
def fixed_window(nums, k):
    # Calculate first window
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    # Slide window
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

## Template 2: Variable Window (Expand)

```python
def variable_window_expand(s):
    char_map = {}
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # Expand window
        char_map[s[right]] = char_map.get(s[right], 0) + 1
        
        # Shrink if needed
        while not valid(char_map):
            char_map[s[left]] -= 1
            if char_map[s[left]] == 0:
                del char_map[s[left]]
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

## Template 3: Variable Window (Contract)

```python
def variable_window_contract(s, t):
    left = 0
    min_length = float('inf')
    window = {}
    target = Counter(t)
    formed = 0
    
    for right in range(len(s)):
        # Expand
        window[s[right]] = window.get(s[right], 0) + 1
        if window[s[right]] == target.get(s[right], 0):
            formed += 1
        
        # Contract when valid
        while formed == len(target):
            min_length = min(min_length, right - left + 1)
            
            window[s[left]] -= 1
            if window[s[left]] < target.get(s[left], 0):
                formed -= 1
            left += 1
    
    return min_length
```

---

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Not Resetting Window State

```python
# WRONG
for right in range(len(nums)):
    window.add(nums[right])
    # Forgot to remove when window moves

# CORRECT
for right in range(len(nums)):
    window.add(nums[right])
    while condition:
        window.remove(nums[left])
        left += 1
```

## Pitfall 2: Off-by-One in Window Size

```python
# WRONG
length = right - left  # Off by one

# CORRECT
length = right - left + 1  # Include both endpoints
```

## Pitfall 3: Not Handling Empty Window

```python
# WRONG
min_length = 0

# CORRECT
min_length = float('inf')
# Then check if still inf at end
```

---

# ADVANCED TECHNIQUES

## Technique 1: Monotonic Deque for Max/Min

```python
from collections import deque

def sliding_window_max(nums, k):
    dq = deque()  # Store indices
    result = []
    
    for i in range(len(nums)):
        # Remove out of window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Maintain decreasing order
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
        
        dq.append(i)
        
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result
```

## Technique 2: Prefix Sum for Subarray Sum

```python
def subarray_sum_k(nums, k):
    prefix_sum = {0: 1}
    current_sum = 0
    count = 0
    
    for num in nums:
        current_sum += num
        if current_sum - k in prefix_sum:
            count += prefix_sum[current_sum - k]
        prefix_sum[current_sum] = prefix_sum.get(current_sum, 0) + 1
    
    return count
```

---

# FINAL MASTERY CHECKLIST

- [ ] Can identify sliding window problems
- [ ] Can code fixed-size window
- [ ] Can code variable-size window
- [ ] Can handle character replacement
- [ ] Can count valid windows
- [ ] Can use monotonic deque
- [ ] Can combine with prefix sum
- [ ] Can optimize window updates
- [ ] Can handle edge cases
- [ ] Can teach sliding window to others

---

# END OF SLIDING WINDOW EXPERT MASTERCLASS

**Total: 40+ Problems | 7 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a SLIDING WINDOW EXPERT.**
