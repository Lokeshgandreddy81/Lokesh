# ARRAYS & HASHING EXPERT MASTERCLASS

Complete Deep-Dive with 50+ LeetCode Problems & Advanced Techniques

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS & FRAMEWORK

- Hash Table Core Concepts
- The 5 Essential Patterns
- Time/Space Trade-offs
- Common Pitfalls

## PART 2: 5 PATTERNS WITH DETAILED PROBLEMS

- Pattern 1: Frequency Counting
- Pattern 2: Lookup & Existence
- Pattern 3: Grouping & Classification
- Pattern 4: Duplicates & Unique Elements
- Pattern 5: Prefix Sums & Range Queries

## PART 3: ADVANCED TECHNIQUES

- Hash Table Optimization
- Array Space Optimization
- Two-Pass Algorithms
- In-Place Operations

## PART 4: 50+ LEETCODE PROBLEMS MAPPED

- Easy (15 problems)
- Medium (25 problems)
- Hard (10 problems)

---

# INTRODUCTION: MASTERING ARRAYS & HASHING

Arrays & Hashing is the foundation pattern. It teaches:

- O(1) lookup instead of O(n) search
- Space-time trade-off (use memory to save time)
- Frequency counting (ubiquitous pattern)
- Problem decomposition (break into subproblems)

**Why master this?**

1. Appears in 40%+ of problems
2. Foundation for advanced structures (heaps, graphs)
3. Practical optimization (production code uses this)
4. Interview favorite (tests thinking, not memorization)

**By the end of this masterclass:**

- You'll recognize hashing problems instantly
- You'll code any variant in 5-10 minutes
- You'll optimize space efficiently
- You'll handle collisions gracefully
- You'll solve 50+ LeetCode problems

# CHAPTER 1: FREQUENCY COUNTING & FREQUENCY MAP

**Problem Type:** Track occurrences of elements

```python
# Template
def frequency_counting(arr):
    freq = {}
    for element in arr:
        freq[element] = freq.get(element, 0) + 1
    return freq  # or process based on requirements
```

## Problem 1.1: Two Sum

**LeetCode 1 (Easy) - CLASSIC**

```python
def twoSum(nums, target):
    """
    Find two indices where nums[i] + nums[j] = target.
    """
    num_map = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        
        # Check if complement exists in map
        if complement in num_map:
            return [num_map[complement], i]
        
        # Store current number
        num_map[num] = i
    
    return []

# Test cases
assert twoSum([2,7,11,15], 9) == [0, 1]
assert twoSum([3,2,4], 6) == [1, 2]
assert twoSum([3,3], 6) == [0, 1]
```

### Problem 1.2: Valid Anagram

#### LeetCode 242 (Easy)

```python
def isAnagram(s, t):
    """
    Check if t is anagram of s.
    Same characters with same frequencies.
    """
    if len(s) != len(t):
        return False
    
    freq_s = {}
    for char in s:
        freq_s[char] = freq_s.get(char, 0) + 1
    
    for char in t:
        if char not in freq_s:
            return False
        freq_s[char] -= 1
        if freq_s[char] < 0:
            return False
    
    return True

# Alternative: One-liner
def isAnagram_v2(s, t):
    return sorted(s) == sorted(t)

# Test
assert isAnagram("anagram", "nagaram") == True
assert isAnagram("rat", "car") == False
```

### Problem 1.3: Contains Duplicate

**LeetCode 217 (Easy)**

```python
def containsDuplicate(nums):
    """Check if array has duplicates"""
    seen = set()
    
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    
    return False

# Alternative
def containsDuplicate_v2(nums):
    return len(nums) != len(set(nums))

# Test
assert containsDuplicate([1,2,3,1]) == True
assert containsDuplicate([1,2,3,4]) == False
```

### Problem 1.4: Contains Duplicate II

**LeetCode 219 (Easy)**

```python
def containsNearbyDuplicate(nums, k):
    """
    Check if duplicate exists within distance k.
    """
    seen = set()
    
    for i in range(len(nums)):
        if nums[i] in seen:
            return True
        
        seen.add(nums[i])
        
        # Keep window size at most k
        if len(seen) > k:
            seen.remove(nums[i - k])
    
    return False

# Test
assert containsNearbyDuplicate([99,99], 2) == True
assert containsNearbyDuplicate([99,99], 1) == False
```

### Problem 1.5: Majority Element

**LeetCode 169 (Easy)**

```python
def majorityElement(nums):
    """
    Find element appearing more than n/2 times.
    Guaranteed to exist.
    """
    freq = {}
    majority_count = len(nums) // 2
    
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
        if freq[num] > majority_count:
            return num
    
    return -1

# Alternative: Boyer-Moore Voting Algorithm (O(1) space)
def majorityElement_v2(nums):
    count = 0
    candidate = None
    
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    
    return candidate

# Test
assert majorityElement([3,2,3]) == 3
assert majorityElement([2,2,1,1,1,2,2]) == 2
```

### Problem 1.6: Top K Frequent Elements

**LeetCode 347 (Medium)**

```python
def topKFrequent(nums, k):
    """
    Find k most frequent elements.
    """
    # Step 1: Count frequencies
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    
    # Step 2: Use min-heap of size k
    import heapq
    
    heap = []
    for num, count in freq.items():
        heapq.heappush(heap, (count, num))
        if len(heap) > k:
            heapq.heappop(heap)
    
    # Step 3: Extract from heap
    return [num for count, num in heap]

# Test
assert set(topKFrequent([1,1,1,2,2,3], 2)) == {1, 2}
assert topKFrequent([1], 1) == [1]
```

## LeetCode Problems - Frequency Counting (Easy/Medium)

1. 1 - Two Sum ***
2. 242 - Valid Anagram **
3. 217 - Contains Duplicate **
4. 219 - Contains Duplicate II **
5. 169 - Majority Element **
6. 347 - Top K Frequent Elements ** (Medium)
7. 1426 - Counting Elements

# CHAPTER 2: GROUP BY & CLASSIFICATION

**Problem Type:** Group elements by some criteria

### Problem 2.1: Group Anagrams

**LeetCode 49 (Medium) - CLASSIC**

```python
def groupAnagrams(strs):
    """
    Group strings that are anagrams of each other.
    """
    anagram_map = {}
    
    for s in strs:
        # Sort to create key (all anagrams have same sorted form)
        key = ''.join(sorted(s))
        
        if key not in anagram_map:
            anagram_map[key] = []
        
        anagram_map[key].append(s)
    
    return list(anagram_map.values())

# Test
assert groupAnagrams(['eat','tea','tan','ate','nat','bat']) == \
    [['eat','tea','ate'], ['tan','nat'], ['bat']]

# Alternative: Use tuple of character counts
def groupAnagrams_v2(strs):
    anagram_map = {}
    
    for s in strs:
        # Create character frequency tuple as key
        from collections import Counter
        key = tuple(sorted(Counter(s).items()))
        
        if key not in anagram_map:
            anagram_map[key] = []
        
        anagram_map[key].append(s)
    
    return list(anagram_map.values())
```

### Problem 2.2: Valid Sudoku

#### LeetCode 36 (Medium)

```python
def isValidSudoku(board):
    """
    Check if 9x9 sudoku board is valid.
    """
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    
    for i in range(9):
        for j in range(9):
            val = board[i][j]
            if val == '.':
                continue
            
            # Check row
            if val in rows[i]:
                return False
            rows[i].add(val)
            
            # Check column
            if val in cols[j]:
                return False
            cols[j].add(val)
            
            # Check box
            box_idx = (i // 3) * 3 + j // 3
            if val in boxes[box_idx]:
                return False
            boxes[box_idx].add(val)
    
    return True
```

# CHAPTER 3: PREFIX SUMS & RANGE QUERIES

## Problem 3.1: Subarray Sum Equals K

**LeetCode 560 (Medium) - CLASSIC**

```python
def subarraySum(nums, k):
    """
    Count subarrays with sum exactly k.
    """
    prefix_sum = {0: 1}  # sum: count
    current_sum = 0
    count = 0
    
    for num in nums:
        current_sum += num
        
        # Check if current_sum - k exists
        if current_sum - k in prefix_sum:
            count += prefix_sum[current_sum - k]
        
        # Add current sum to map
        prefix_sum[current_sum] = prefix_sum.get(current_sum, 0) + 1
    
    return count

# Test
assert subarraySum([1,1,1], 2) == 2
assert subarraySum([1,2,3], 3) == 2
```

## Problem 3.2: Product of Array Except Self

**LeetCode 238 (Medium)**

```python
def productExceptSelf(nums):
    """Product of all except current (no division!)"""
    n = len(nums)
    result = [1] * n
    
    # Left products
    for i in range(1, n):
        result[i] = result[i-1] * nums[i-1]
    
    # Right products
    right = 1
    for i in range(n-1, -1, -1):
        result[i] *= right
        right *= nums[i]
    
    return result

# Test
assert productExceptSelf([1,2,3,4]) == [24,12,8,6]
```

### Pattern 5.3: Encode Decode Strings

**LeetCode 271 (Medium)**

```python
def encode(strs):
    """Encode list of strings to single string"""
    result = ""
    for s in strs:
        result += str(len(s)) + "#" + s
    return result

def decode(s):
    """Decode single string to list of strings"""
    result = []
    i = 0
    while i < len(s):
        j = s.index("#", i)
        length = int(s[i:j])
        result.append(s[j+1:j+1+length])
        i = j + 1 + length
    return result

# Test
assert decode(encode(["lint","code","love","you"])) == \
    ["lint","code","love","you"]
```

# COMPREHENSIVE LEETCODE MAPPING (50+ PROBLEMS)

## Easy (15 Problems)

1. 1 - Two Sum ***
2. 217 - Contains Duplicate **
3. 242 - Valid Anagram **
4. 169 - Majority Element **
5. 27 - Remove Element *
6. 387 - First Unique Character in String *
7. 202 - Happy Number **
8. 205 - Isomorphic Strings *
9. 219 - Contains Duplicate II **
10. 290 - Word Pattern *
11. 349 - Intersection of Two Arrays *
12. 350 - Intersection of Two Arrays II *
13. 383 - Ransom Note *
14. 1426 - Counting Elements *
15. 1480 - Running Sum of 1d Array *

## Medium (25 Problems)

1. 2 - Add Two Numbers (linked list variant)
2. 3 - Longest Substring Without Repeating (sliding window variant)
3. 15 - 3Sum (two pointers variant)
4. 49 - Group Anagrams ***
5. 36 - Valid Sudoku **
6. 347 - Top K Frequent Elements **
7. 454 - 4Sum II **
8. 560 - Subarray Sum Equals K ***
9. 238 - Product of Array Except Self **
10. 128 - Longest Consecutive **
11. 220 - Contains Duplicate III **
12. 523 - Continuous Subarray Sum **
13. 53 - Maximum Subarray **
14. 525 - Contiguous Array **
15. 535 - Encode and Decode TinyURL **
16. 271 - Encode and Decode Strings **
17. 380 - Insert Delete GetRandom O(1) **
18. 287 - Find the Duplicate Number **
19. 1099 - Two Sum Less Than K **
20. 1169 - Invalid Transactions **
21. 1218 - Longest Arithmetic Subsequence **
22. 1418 - Display Table **
23. 1436 - Destination City **
24. 1452 - People Whose List of Favorite Companies **
25. 1500 - Design a File Sharing System **

## Hard (10 Problems)

1. 4 - Median of Two Sorted Arrays ***
2. 30 - Substring with Concatenation of All Words **
3. 128 - Longest Consecutive ** (also Medium level)
4. 149 - Max Points on a Line **
5. 432 - All O`one Data Structure **
6. 460 - LFU Cache **
7. 473 - Matchsticks to Square **
8. 588 - Design In-Memory File System **
9. 1044 - Longest Duplicate Substring **
10. 1157 - Online Majority Element In Subarray **

# ADVANCED TECHNIQUES

## Technique 1: Hash Table Optimization

```python
# Use Counter for cleaner code
from collections import Counter

def frequency_counting_v2(arr):
    freq = Counter(arr)
    # freq[element] gives count
    # freq.most_common(k) gives k most frequent
    return freq.most_common(1)
```

## Technique 2: Array as Hash Map

```python
def first_missing_positive(nums):
    """
    Use array positions as hash map.
    Mark presence by negating value at index.
    """
    n = len(nums)
    
    # Convert to positive range
    for i in range(n):
        if nums[i] <= 0 or nums[i] > n:
            nums[i] = n + 1
    
    # Mark presence
    for num in nums:
        idx = abs(num) - 1
        if 0 <= idx < n:
            nums[idx] = -abs(nums[idx])
    
    # Find first positive index
    for i in range(n):
        if nums[i] > 0:
            return i + 1
    
    return n + 1
```

## Technique 3: Two-Pass with Different Hashes

```python
def isomorphic_strings(s, t):
    """
    Map characters from s to t.
    Check bidirectional mapping.
    """
    s_to_t = {}
    t_to_s = {}
    
    for sc, tc in zip(s, t):
        if sc in s_to_t:
            if s_to_t[sc] != tc:
                return False
        else:
            s_to_t[sc] = tc
        
        if tc in t_to_s:
            if t_to_s[tc] != sc:
                return False
        else:
            t_to_s[tc] = sc
    
    return True
```

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Off-by-One in Prefix Sum

```python
# WRONG
prefix = []
for i in range(len(arr)):
    prefix.append(prefix[-1] + arr[i])  # Index error on first!

# CORRECT
prefix = [0]
for i in range(len(arr)):
    prefix.append(prefix[-1] + arr[i])

# Now prefix[j] - prefix[i] = sum(arr[i:j])
```

## Pitfall 2: Not Handling Empty Cases

```python
# WRONG
freq = {}
most_common = max(freq, key=freq.get)  # Fails if freq is empty

# CORRECT
most_common = max(freq, key=freq.get) if freq else None
```

## Pitfall 3: Mutating Dict While Iterating

```python
# WRONG
for key in freq:
    if freq[key] < threshold:
        del freq[key]  # RuntimeError!

# CORRECT
for key in list(freq.keys()):  # Iterate over copy
    if freq[key] < threshold:
        del freq[key]

# Or collect to delete
to_delete = [k for k, v in freq.items() if v < threshold]
for k in to_delete:
    del freq[k]
```

# OPTIMIZATION STRATEGIES

## Strategy 1: Use defaultdict

```python
from collections import defaultdict

# Instead of:
freq = {}
for num in nums:
    freq[num] = freq.get(num, 0) + 1

# Use:
freq = defaultdict(int)
for num in nums:
    freq[num] += 1
```

## Strategy 2: Use Counter for Common Operations

```python
from collections import Counter

# Most common n elements
counter = Counter(nums)
counter.most_common(n)  # Returns list of (element, count) tuples

# Total count
sum(counter.values())
# Intersection
counter1 & counter2
# Union
counter1 | counter2
```

## Strategy 3: Early Exit

```python
def has_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True  # Exit early!
        seen.add(num)
    return False
```

# FINAL MASTERY CHECKLIST

- [ ] Can identify hashing problems instantly
- [ ] Can code two-sum in 1 minute
- [ ] Can code frequency counting in 2 minutes
- [ ] Can code group anagrams in 3 minutes
- [ ] Can handle prefix sums with negatives
- [ ] Can use hash map as dictionary/lookup
- [ ] Can use hash set for existence checks
- [ ] Can handle hash collisions gracefully
- [ ] Can solve all 50 mapped problems
- [ ] Can optimize space with clever structures
- [ ] Can combine hashing with sorting
- [ ] Can teach hashing to others

---

# END OF ARRAYS & HASHING EXPERT MASTERCLASS

**Total: 50+ Problems | 5 Patterns | 40+ Code Examples | Complete Mastery**

**You are now an ARRAYS & HASHING LEGEND.**
