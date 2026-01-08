# CHAPTER 10: HEAPS & PRIORITY QUEUES MASTERY

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Heap Core Concepts
- The 6 Essential Patterns
- Min/Max Heap Operations
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Top K Elements
- Pattern 2: Merge Operations
- Pattern 3: Median Finding
- Pattern 4: Scheduling
- Pattern 5: Frequency Problems
- Pattern 6: Advanced Heap Problems

## PART 3: LEETCODE PROBLEMS MAPPED
- Easy (5 problems)
- Medium (20 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING HEAPS

Heaps are complete binary trees with heap property:
- Min Heap: Parent ≤ Children
- Max Heap: Parent ≥ Children
- O(log n) insert/extract
- O(1) access to min/max

**Why master this?**

1. Essential for priority queues
2. Efficient for top K problems
3. Real-world applications
4. Interview favorite

---

# CHAPTER 1: BASIC HEAP OPERATIONS

## Python heapq Module

```python
import heapq

# Min heap (default)
heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappush(heap, 2)
heapq.heappop(heap)  # Returns 1 (smallest)

# Max heap (use negative values)
heap = []
heapq.heappush(heap, -3)
heapq.heappush(heap, -1)
-largest = -heapq.heappop(heap)  # Returns 3
```

## Heap Implementation

```python
class MinHeap:
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left(self, i):
        return 2 * i + 1
    
    def right(self, i):
        return 2 * i + 2
    
    def insert(self, val):
        self.heap.append(val)
        self.heapify_up(len(self.heap) - 1)
    
    def heapify_up(self, i):
        while i > 0 and self.heap[self.parent(i)] > self.heap[i]:
            self.heap[i], self.heap[self.parent(i)] = \
                self.heap[self.parent(i)], self.heap[i]
            i = self.parent(i)
    
    def extract_min(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heapify_down(0)
        return root
    
    def heapify_down(self, i):
        smallest = i
        left = self.left(i)
        right = self.right(i)
        
        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right
        
        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.heapify_down(smallest)
```

---

# CHAPTER 2: TOP K ELEMENTS

## Kth Largest Element

**LeetCode 215 (Medium)**

```python
def findKthLargest(nums, k):
    """
    Find kth largest element.
    """
    import heapq
    
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    
    return heap[0]
```

## Top K Frequent Elements

**LeetCode 347 (Medium)**

```python
def topKFrequent(nums, k):
    """
    Find k most frequent elements.
    """
    from collections import Counter
    import heapq
    
    freq = Counter(nums)
    heap = []
    
    for num, count in freq.items():
        heapq.heappush(heap, (count, num))
        if len(heap) > k:
            heapq.heappop(heap)
    
    return [num for count, num in heap]
```

## Top K Frequent Words

**LeetCode 692 (Medium)**

```python
def topKFrequent(words, k):
    """
    Find k most frequent words, sorted by frequency then lexicographically.
    """
    from collections import Counter
    import heapq
    
    freq = Counter(words)
    
    heap = []
    for word, count in freq.items():
        heapq.heappush(heap, (-count, word))
    
    return [heapq.heappop(heap)[1] for _ in range(k)]
```

---

# CHAPTER 3: MERGE OPERATIONS

## Merge K Sorted Lists

**LeetCode 23 (Hard)**

```python
def mergeKLists(lists):
    """
    Merge k sorted linked lists.
    """
    import heapq
    
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    
    dummy = ListNode(0)
    curr = dummy
    
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    
    return dummy.next
```

## Find K Pairs with Smallest Sums

**LeetCode 373 (Medium)**

```python
def kSmallestPairs(nums1, nums2, k):
    """
    Find k pairs with smallest sums.
    """
    import heapq
    
    heap = []
    for i in range(min(k, len(nums1))):
        heapq.heappush(heap, (nums1[i] + nums2[0], i, 0))
    
    result = []
    while heap and len(result) < k:
        sum_val, i, j = heapq.heappop(heap)
        result.append([nums1[i], nums2[j]])
        
        if j + 1 < len(nums2):
            heapq.heappush(heap, (nums1[i] + nums2[j+1], i, j+1))
    
    return result
```

---

# CHAPTER 4: MEDIAN FINDING

## Find Median from Data Stream

**LeetCode 295 (Hard)**

```python
class MedianFinder:
    """
    Find median using two heaps.
    """
    def __init__(self):
        self.small = []  # Max heap (negative values)
        self.large = []  # Min heap
    
    def addNum(self, num):
        heapq.heappush(self.small, -num)
        
        if self.small and self.large and -self.small[0] > self.large[0]:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        
        if len(self.large) > len(self.small) + 1:
            heapq.heappush(self.small, -heapq.heappop(self.large))
    
    def findMedian(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        else:
            return (-self.small[0] + self.large[0]) / 2
```

---

# CHAPTER 5: SCHEDULING PROBLEMS

## Meeting Rooms II

**LeetCode 253 (Medium)**

```python
def minMeetingRooms(intervals):
    """
    Find minimum rooms needed.
    """
    intervals.sort(key=lambda x: x[0])
    heap = []
    
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heappop(heap)
        heapq.heappush(heap, end)
    
    return len(heap)
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (5 Problems)

1. 703 - Kth Largest Element in Stream **
2. 1046 - Last Stone Weight **
3. 215 - Kth Largest Element **
4. 451 - Sort Characters By Frequency **
5. 973 - K Closest Points to Origin **

## Medium (20 Problems)

1. 23 - Merge K Sorted Lists **
2. 215 - Kth Largest Element **
3. 253 - Meeting Rooms II **
4. 295 - Find Median from Data Stream **
5. 347 - Top K Frequent Elements **
6. 373 - Find K Pairs with Smallest Sums **
7. 378 - Kth Smallest Element in Sorted Matrix **
8. 451 - Sort Characters By Frequency **
9. 621 - Task Scheduler **
10. 632 - Smallest Range Covering Elements from K Lists **
11. 658 - Find K Closest Elements **
12. 692 - Top K Frequent Words **
13. 703 - Kth Largest Element in Stream **
14. 767 - Reorganize String **
15. 778 - Swim in Rising Water **
16. 973 - K Closest Points to Origin **
17. 1046 - Last Stone Weight **
18. 1167 - Minimum Cost to Connect Sticks **
19. 1642 - Furthest Building You Can Reach **
20. 1834 - Single-Threaded CPU **

## Hard (5 Problems)

1. 23 - Merge K Sorted Lists **
2. 295 - Find Median from Data Stream **
3. 218 - The Skyline Problem **
4. 358 - Rearrange String k Distance Apart **
5. 502 - IPO **

---

# FINAL MASTERY CHECKLIST

- [ ] Can implement heap operations
- [ ] Can solve top K problems
- [ ] Can merge sorted structures
- [ ] Can find median
- [ ] Can handle scheduling
- [ ] Can optimize with heaps
- [ ] Can solve all mapped problems
- [ ] Can teach heaps to others

---

# END OF HEAPS & PRIORITY QUEUES MASTERY

**Total: 30+ Problems | 6 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a HEAPS & PRIORITY QUEUES MASTER.**
