# CHAPTER 6: LINKED LIST MASTERY

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Linked List Core Concepts
- The 7 Essential Patterns
- Time/Space Complexity
- Common Pitfalls

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Basic Operations
- Pattern 2: Fast & Slow Pointers
- Pattern 3: Reverse Linked List
- Pattern 4: Merge Operations
- Pattern 5: Cycle Detection
- Pattern 6: Intersection Problems
- Pattern 7: Advanced Manipulation

## PART 3: LEETCODE PROBLEMS MAPPED
- Easy (15 problems)
- Medium (20 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING LINKED LISTS

Linked Lists are fundamental data structures:
- Dynamic size
- Efficient insertion/deletion
- No random access
- Pointer manipulation skills

**Why master this?**

1. Foundation for trees, graphs
2. Interview favorite
3. Tests pointer skills
4. Understanding memory

---

# CHAPTER 1: BASIC OPERATIONS

## Reverse Linked List

**LeetCode 206 (Easy) - CLASSIC**

```python
def reverseList(head):
    """
    Reverse linked list iteratively.
    """
    prev = None
    curr = head
    
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    
    return prev
```

## Reverse Linked List II

**LeetCode 92 (Medium)**

```python
def reverseBetween(head, left, right):
    """
    Reverse nodes from position left to right.
    """
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    # Move to left position
    for _ in range(left - 1):
        prev = prev.next
    
    # Reverse
    curr = prev.next
    for _ in range(right - left):
        next_node = curr.next
        curr.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node
    
    return dummy.next
```

---

# CHAPTER 2: FAST & SLOW POINTERS

## Find Middle Node

**LeetCode 876 (Easy)**

```python
def middleNode(head):
    """
    Find middle node using fast-slow pointers.
    """
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow
```

## Remove Nth Node From End

**LeetCode 19 (Medium)**

```python
def removeNthFromEnd(head, n):
    """
    Remove nth node from end.
    """
    dummy = ListNode(0)
    dummy.next = head
    
    first = second = dummy
    
    for _ in range(n + 1):
        first = first.next
    
    while first:
        first = first.next
        second = second.next
    
    second.next = second.next.next
    return dummy.next
```

---

# CHAPTER 3: CYCLE DETECTION

## Linked List Cycle

**LeetCode 141 (Easy)**

```python
def hasCycle(head):
    """
    Detect cycle using Floyd's algorithm.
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

## Linked List Cycle II

**LeetCode 142 (Medium)**

```python
def detectCycle(head):
    """
    Find cycle start node.
    """
    if not head or not head.next:
        return None
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None
    
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow
```

---

# CHAPTER 4: MERGE OPERATIONS

## Merge Two Sorted Lists

**LeetCode 21 (Easy)**

```python
def mergeTwoLists(list1, list2):
    """
    Merge two sorted linked lists.
    """
    dummy = ListNode(0)
    curr = dummy
    
    while list1 and list2:
        if list1.val < list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next
        curr = curr.next
    
    curr.next = list1 or list2
    return dummy.next
```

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

---

# CHAPTER 5: ADVANCED MANIPULATION

## Copy List with Random Pointer

**LeetCode 138 (Medium)**

```python
def copyRandomList(head):
    """
    Deep copy linked list with random pointers.
    """
    if not head:
        return None
    
    # Step 1: Create interleaved copy
    curr = head
    while curr:
        new_node = Node(curr.val)
        new_node.next = curr.next
        curr.next = new_node
        curr = new_node.next
    
    # Step 2: Copy random pointers
    curr = head
    while curr:
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next
    
    # Step 3: Separate lists
    old_head = head
    new_head = head.next
    curr_old = old_head
    curr_new = new_head
    
    while curr_old:
        curr_old.next = curr_old.next.next
        curr_new.next = curr_new.next.next if curr_new.next else None
        curr_old = curr_old.next
        curr_new = curr_new.next
    
    return new_head
```

## Reorder List

**LeetCode 143 (Medium)**

```python
def reorderList(head):
    """
    Reorder: L0 -> L1 -> ... -> Ln-1 -> Ln
    to: L0 -> Ln -> L1 -> Ln-1 -> ...
    """
    if not head or not head.next:
        return
    
    # Find middle
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    # Reverse second half
    prev = None
    curr = slow.next
    slow.next = None
    
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    
    # Merge
    first, second = head, prev
    while second:
        temp1, temp2 = first.next, second.next
        first.next = second
        second.next = temp1
        first, second = temp1, temp2
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (15 Problems)

1. 206 - Reverse Linked List ***
2. 21 - Merge Two Sorted Lists **
3. 141 - Linked List Cycle **
4. 876 - Middle of Linked List **
5. 234 - Palindrome Linked List **
6. 83 - Remove Duplicates from Sorted List **
7. 203 - Remove Linked List Elements **
8. 237 - Delete Node in Linked List **
9. 160 - Intersection of Two Linked Lists **
10. 1290 - Convert Binary Number to Integer **
11. 328 - Odd Even Linked List **
12. 707 - Design Linked List **
13. 206 - Reverse Linked List (repeat)
14. 21 - Merge Two Sorted Lists (repeat)
15. 876 - Middle of Linked List (repeat)

## Medium (20 Problems)

1. 2 - Add Two Numbers **
2. 19 - Remove Nth Node From End **
3. 24 - Swap Nodes in Pairs **
4. 92 - Reverse Linked List II **
5. 138 - Copy List with Random Pointer **
6. 142 - Linked List Cycle II **
7. 143 - Reorder List **
8. 146 - LRU Cache **
9. 148 - Sort List **
10. 328 - Odd Even Linked List **
11. 445 - Add Two Numbers II **
12. 725 - Split Linked List in Parts **
13. 817 - Linked List Components **
14. 86 - Partition List **
15. 61 - Rotate List **
16. 82 - Remove Duplicates from Sorted List II **
17. 109 - Convert Sorted List to Binary Search Tree **
18. 147 - Insertion Sort List **
19. 430 - Flatten a Multilevel Doubly Linked List **
20. 708 - Insert into Sorted Circular Linked List **

## Hard (5 Problems)

1. 23 - Merge K Sorted Lists **
2. 25 - Reverse Nodes in k-Group **
3. 138 - Copy List with Random Pointer **
4. 432 - All O`one Data Structure **
5. 460 - LFU Cache **

---

# LINKED LIST TEMPLATES

## Template 1: Two Pointers

```python
def two_pointers(head):
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow
```

## Template 2: Reverse

```python
def reverse(head):
    prev = None
    curr = head
    
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    
    return prev
```

---

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Losing Reference

```python
# WRONG
curr = head
curr = curr.next
# Lost original head

# CORRECT
curr = head
# Keep head separate, use curr for traversal
```

## Pitfall 2: Not Handling Empty List

```python
# WRONG
head.next = new_node

# CORRECT
if not head:
    return new_node
```

---

# FINAL MASTERY CHECKLIST

- [ ] Can reverse linked list
- [ ] Can detect cycles
- [ ] Can find middle node
- [ ] Can merge lists
- [ ] Can handle edge cases
- [ ] Can manipulate pointers correctly
- [ ] Can solve all mapped problems
- [ ] Can teach linked lists to others

---

# END OF LINKED LIST MASTERY

**Total: 40+ Problems | 7 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a LINKED LIST MASTER.**
