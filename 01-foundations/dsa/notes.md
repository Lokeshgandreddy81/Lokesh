Perfect, Lokesh. I’ll follow the exact **section and format structure** from your original PDF and insert the **enhancements and additions** directly within that format. This way, you can easily **update your copy** by replacing or adding only the new parts.

---

### ✅ **UPDATED | Core Areas Covered:**

Got it! Here's an enhanced summary for **Foundations** including your new points:

---

## 1. Foundations: Must-Know Basics

### Complexity

* **Time Complexity:** Measures how running time grows with input size (Big O notation).
* **Space Complexity:** Amount of memory used by an algorithm.
* **Common Complexities:** O(1), O(log n), O(n), O(n log n), O(n²), etc.
* **Why Important:** Helps evaluate efficiency and scalability.

### Recursion

* **Definition:** Function calling itself to solve smaller subproblems.
* **Base Case:** Condition to stop recursion.
* **Recursive Case:** Subproblem breakdown.
* **Tail vs Head Recursion:**

  * **Head Recursion:** Recursive call happens before processing.
  * **Tail Recursion:** Recursive call is the last operation, allowing optimization (tail call optimization in some languages).
* **Recursion Tree Visualization:**

  * Draws the sequence of recursive calls as a tree.
  * Helps analyze time complexity by counting nodes/levels.
  * Useful for understanding divide-and-conquer algorithms (e.g., Merge Sort).

### Iteration

* **Definition:** Repeated execution of code using loops (for, while).
* **Use Cases:** When recursion can be converted to iterative loops for performance gains.
* **Comparisons:** Recursion often easier for divide-and-conquer, iteration better for linear traversals.

---

### Visual Tip: Recursion Tree Example

For a function `fib(n)`:

```
fib(4)
├─ fib(3)
│  ├─ fib(2)
│  ├─ fib(1)
├─ fib(2)
```

Counting nodes shows exponential calls, explaining `O(2^n)` complexity.

---




Here’s your updated **Linear Data Structures** section with the new topics added:

---

## 2. Linear Data Structures: Essential for Building Logic

### Arrays

* Fixed-size or dynamic collections of elements.
* Indexed access in O(1).
* Useful for sorting, searching, and partitioning problems.

### Dutch National Flag Problem (3-way Partitioning)

* Problem: Sort an array containing three distinct values (e.g., 0,1,2).
* Algorithm: Maintain three pointers — low, mid, high.
* Time Complexity: O(n), In-place, single pass.
* Application: Efficiently separate groups without extra space.

### Strings

* Arrays of characters.
* Manipulation: substring, concatenation, pattern matching.
* Important algorithms: KMP, Rabin-Karp, Trie for prefix searches.

### Linked Lists

* Nodes connected via pointers.
* Types: Singly, Doubly, Circular.
* Good for dynamic insertions/deletions.

### Copy List with Random Pointers

* Linked list where each node has a random pointer in addition to next pointer.
* Challenge: Create a deep copy with correct next and random pointers.
* Approach: Using hashmap or weaving nodes in-place.
* Importance: Tests pointer manipulation skills.

### Stacks

* LIFO (Last In First Out) structure.
* Applications: Expression evaluation, backtracking, recursion simulation.

### Queues

* FIFO (First In First Out) structure.
* Variants: Simple queue, circular queue, deque.
* Applications: BFS traversal, scheduling.

---

Here's the updated **Non-Linear Structures** section with the new advanced topics added:

---

## 3. Non-Linear Structures: Deep Problem-Solving

### Trees (All Types)

* Binary Trees, Binary Search Trees, AVL Trees, Red-Black Trees, Segment Trees, etc.
* Traversals: Preorder, Inorder, Postorder, Level Order.

### Vertical & Diagonal Traversals (Tree)

* **Vertical Traversal:** Nodes grouped by their vertical columns (horizontal distance from root).
* **Diagonal Traversal:** Nodes grouped along diagonals (usually right-to-left or left-to-right).
* Applications: Visualizing trees, complex queries on hierarchical data.

### Morris Traversal (O(1) Space Tree Traversal)

* Inorder tree traversal without recursion or stack.
* Uses threaded binary tree concept to temporarily modify the tree.
* Space complexity: O(1), Time complexity: O(n).
* Important for memory-constrained environments.

### Graphs

* Represented as adjacency list or matrix.
* Types: Directed, Undirected, Weighted, Unweighted.
* Algorithms: DFS, BFS, Dijkstra, Bellman-Ford, Floyd-Warshall.

### Bridges and Articulation Points (Graph - Tarjan’s Algorithm)

* **Bridges:** Edges that, if removed, increase number of connected components.
* **Articulation Points:** Nodes whose removal increases number of connected components.
* **Tarjan’s Algorithm:** Uses DFS and low-link values to find them in O(V+E).
* Applications: Network reliability, critical infrastructure analysis.

### Tries

* Prefix trees for efficient string searches.
* Used in autocomplete, dictionary implementations.

### AutoComplete System (Trie)

* Construct a trie for a set of words.
* Given a prefix, efficiently return all words starting with that prefix.
* Application: Search engines, text prediction.

### Heaps

* Complete binary trees satisfying heap property (max or min).
* Used for priority queues, heap sort, and efficient median finding.

---


Here’s the updated **Techniques & Paradigms** section including your new advanced topics:

---

## 4. Techniques & Paradigms: Algorithmic Backbone

### Core Techniques:

* **Sorting:** QuickSort, MergeSort, HeapSort, Counting Sort, Radix Sort.
* **Searching:** Binary Search, Exponential Search, Ternary Search.
* **Backtracking:** Exploring all possible solutions by trying partial solutions and abandoning if invalid.
* **Dynamic Programming (DP):** Breaking problems into overlapping subproblems and storing results.
* **Greedy Algorithms:** Making locally optimal choices at each step.

### 🆕 Advanced Additions:

#### Meet-in-the-Middle (Advanced Problem Solving)

* Technique to split a problem into two halves to reduce exponential complexity.
* Common in subset sum, combinatorial problems where direct brute force is expensive.
* Example: For a problem with $2^n$ subsets, split into two halves of size $n/2$, then combine results in $O(2^{n/2})$.

#### Space Optimization in DP

* Reducing DP memory usage by storing only necessary states.
* Examples:

  * Using rolling arrays to keep track of just the previous row/column in 2D DP.
  * Compressing states when only a few variables depend on previous computations.
* Important for memory efficiency in large problems.

#### Dynamic Programming Patterns Recognition

* Identifying common DP patterns helps in quickly formulating solutions:

  * **Knapsack pattern**
  * **Longest subsequence/subarray pattern**
  * **Coin change pattern**
  * **Partition and subset problems**
  * **Grid and matrix traversal pattern**
* Learning to recognize these saves time during problem solving.

---

Here’s your updated **Specialized Topics** section with the new advanced concepts added:

---

## 5. Specialized Topics: Advanced Problem-Solving Tools

### Core Topics:

* **Bit Manipulation:** Using bitwise operators to solve problems efficiently (e.g., checking bits, toggling, counting).
* **Sliding Window:** Technique to solve problems involving contiguous segments efficiently.
* **Union-Find (Disjoint Set Union):** Data structure to manage partitioning of sets, useful for connectivity and cycle detection.
* **Segment Trees:** Data structure for range queries and updates.

### 🆕 Advanced Additions:

#### XOR Trie (Maximum XOR Pair Problem)

* Specialized Trie structure storing bits of numbers to efficiently find the pair with maximum XOR.
* Used in problems where you want max XOR of any two elements in an array.
* Complexity: O(n \* log M), where M is max number bit-length.

#### Difference Arrays

* Array technique to perform range update queries efficiently.
* Instead of updating every element in a range, update the difference array and reconstruct the original array when needed.
* Great for interval updates in O(1) per update.

#### Randomized Algorithms

* Use randomness to simplify or speed up algorithms.
* Examples:

  * **Reservoir Sampling:** Randomly pick k samples from an unknown size stream.
  * **Randomized Set:** Data structure supporting insert, delete, and getRandom in O(1).
* Useful in big data or streaming scenarios where deterministic methods are costly.

---

Here’s the updated **Math & Utility** section with your new advanced topics included:

---

## 6. Math & Utility: Foundations for Competitive Programming & Interviews

### Core Topics:

* **Number Theory:** Prime numbers, GCD, LCM, factorization.
* **Combinatorics:** Permutations, combinations, Pascal’s triangle.
* **Modular Arithmetic:** Handling large numbers with modulo operations, modular addition, subtraction, multiplication.

### 🆕 Advanced Additions:

#### Modular Inverse

* Used to find multiplicative inverse modulo a prime number.
* Essential for division operations under modular arithmetic.
* Typically computed using Extended Euclidean algorithm or Fermat’s Little Theorem.

#### Euler’s Totient Function (φ(n))

* Counts integers up to n that are coprime with n.
* Used in RSA encryption and advanced modular computations.
* Plays a key role in reducing powers modulo n (Euler’s theorem).

#### Matrix Exponentiation

* Technique to compute nth term of linear recurrences efficiently.
* Reduces complexity from O(n) to O(log n) by raising transformation matrices to power.
* Commonly used in Fibonacci, combinatorial sequence problems.

#### Number Theoretic DP (NT-DP)

* Combines number theory and dynamic programming.
* Examples include counting sequences with divisibility constraints, or problems involving prime factorizations and DP states.
* Requires understanding of prime factorization, multiplicative functions integrated with DP.

---

Here’s your **System Design-Oriented Problems** section updated with the new advanced topics:

---

## 7. System Design-Oriented Problems

### Core Topics:

* **LRU Cache:** Design and implement Least Recently Used cache using HashMap + Doubly Linked List.
* **Median Finder:** Data structure to efficiently find median from a data stream (often using two Heaps).
* **Randomized Set:** Insert, delete, and get random element in O(1) time using HashMap + Array/List.

### 🆕 Advanced Additions:

#### Auto-complete using Trie + Heap

* Combine Trie data structure for prefix search with a max-heap (or priority queue) to store and retrieve top-k suggestions efficiently.
* Useful in search engines, mobile keyboards, and any predictive text features.

#### TinyURL / URL Shortener Logic

* Design a URL shortening service using:

  * HashMaps for storing the mapping of short URL → long URL.
  * Base conversion (e.g., Base62) to convert incremental IDs to short alphanumeric strings.
* Consider collision handling, scalability, and redirection performance.

---

---

---

Here’s a clear and concise breakdown for your **Basics** section including the new additions:

---

### 1. Basics

#### Time and Space Complexity

* Understand how algorithms scale with input size.
* Time Complexity: How runtime grows.
* Space Complexity: How memory usage grows.

#### Asymptotic Notations

* **Big O (O)**: Upper bound, worst-case scenario.
* **Theta (Θ)**: Tight bound, average case.
* **Omega (Ω)**: Lower bound, best-case scenario.

#### Recursion

* A function calling itself to solve smaller subproblems.
* Base case to stop recursion.
* Useful in divide and conquer, backtracking.

#### 🆕 Tail Recursion vs Head Recursion

* **Tail Recursion**: Recursive call is the last operation. Optimizable by compilers (can reuse stack frame).
* **Head Recursion**: Recursive call happens before any processing, causing additional stack frames.

#### 🆕 Recursion Tree Visuals

* Draw recursion tree for problems to understand:

  * How many calls are made.
  * How work divides at each level.
  * Total cost calculation by summing levels.
* Helps in deriving time complexity intuitively.

#### Iteration

* Looping constructs (for, while).
* Alternative to recursion for many problems.
* Often more memory-efficient than recursion.

---

Here’s a detailed outline for **Arrays** including your new topics:

---

### 2. Arrays

#### One-Dimensional Array

* Linear collection of elements.
* Fixed size, indexed access.
* Common operations: traversal, search, insert, delete.

#### Two-Dimensional Array

* Array of arrays (matrix).
* Row-column access.
* Used for grids, tables, dynamic programming.

#### Array Manipulation

* Techniques to update or rearrange arrays.
* In-place operations vs creating new arrays.

#### Prefix Sum

* Precompute cumulative sums for fast range queries.
* Example: sum of elements between indices i and j in O(1).

#### Sliding Window

* Technique to handle contiguous segments efficiently.
* Used in maximum sum subarray, substring problems.
* Maintain a window of variable size and slide it.

#### Two Pointers

* Use two indices to solve problems with sorted arrays or strings.
* Examples: Pair sum, removing duplicates, partitioning.

#### Kadane’s Algorithm

* Find maximum sum contiguous subarray.
* Dynamic programming approach with O(n) time.

#### 🆕 Dutch National Flag Problem

* Sort array with three distinct values in a single pass.
* Use three pointers to partition array into three groups efficiently.

#### 🆕 Merge Intervals (Overlapping Intervals)

* Given intervals, merge all overlapping ones.
* Sort by start time, iterate, and merge when overlap occurs.

---

Here’s a structured outline for **Strings**, including the new additions:

---

### **3. Strings**

#### String Basics

* Immutable character arrays (in most languages).
* Declaration, initialization, traversal.
* Understanding ASCII/Unicode values.

#### String Manipulation

* Reversal, concatenation, slicing.
* Removing/adding characters, trimming whitespace.
* Conversion: to/from char arrays or integers.

#### String Matching Algorithms

* **Naive Matching**

  * Compare pattern with each substring.
  * Time complexity: O(m \* n), where m = pattern length, n = text length.

* **KMP Algorithm (Knuth-Morris-Pratt)**

  * Preprocesses pattern to avoid redundant comparisons.
  * Time complexity: O(n + m).
  * Uses LPS (Longest Prefix Suffix) array.

* **Rabin-Karp Algorithm**

  * Hashing-based pattern matching.
  * Efficient for multiple pattern matching.
  * Average case: O(n + m), worst case: O(nm).

#### Anagram and Palindrome Problems

* **Anagram:** Same characters, different order.

  * Use character count arrays or sorted strings.
* **Palindrome:** Same forwards and backwards.

  * Two pointers, center expansion, dynamic programming.

#### Pattern Matching

* Finding occurrences of a pattern or regular expression.
* Includes wildcard matching, regex, or masked patterns.

---

### 🆕 Additions:

#### 🆕 Longest Palindromic Substring

* Find the longest contiguous substring that’s a palindrome.
* Approaches:

  * Expand Around Center (O(n²) time, O(1) space)
  * Dynamic Programming (O(n²) time, O(n²) space)
  * Manacher’s Algorithm (O(n) time)

#### 🆕 String Compression

* Compress a string like `"aabcccccaaa"` → `"a2b1c5a3"`.
* Typically asked with constraints (e.g., return original if compressed isn’t shorter).
* Focus on in-place vs new string creation.

---
Here’s a detailed breakdown of the **Hashing** section, including the new additions:

---

### **4. Hashing**

#### Hash Tables (Dictionaries)

* **Definition:** Key-value pair data structure.
* Common operations: Insert, Delete, Search — O(1) average time.
* Examples in programming languages:

  * Python: `dict`
  * Java: `HashMap`
  * C++: `unordered_map`

#### Frequency Counter

* Count occurrences of elements (characters, numbers, etc.).
* Common use cases:

  * Checking for anagrams.
  * Finding majority elements.
  * Character frequency maps.

```python
from collections import Counter
Counter("hello")  # {'h':1, 'e':1, 'l':2, 'o':1}
```

#### Hash Maps vs Hash Sets

* **HashMap / Dictionary** stores key-value pairs.
* **HashSet / Set** stores only unique keys.
* HashSet is useful for constant time lookup when only presence/absence matters.

#### Collision Handling

* When two keys hash to the same index.
* Techniques:

  * **Chaining:** Store a list at each bucket.
  * **Open Addressing:** Probe to find next available slot.

---

### 🆕 Additions:

#### 🆕 Longest Consecutive Sequence

* **Problem:** Given an unsorted array, find the length of the longest sequence of consecutive integers.
* **Optimal approach:** Use a `set` for O(1) lookups.
* Time complexity: O(n)

```python
def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0

    for num in num_set:
        if num - 1 not in num_set:  # start of sequence
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)

    return longest
```

#### 🆕 Group Anagrams

* **Problem:** Group words that are anagrams of each other.
* **Approach:** Use sorted string as a hash key.

```python
from collections import defaultdict

def group_anagrams(words):
    anagrams = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))
        anagrams[key].append(word)
    return list(anagrams.values())
```

---

Here’s a complete and enhanced outline of the **Searching** section with your new additions:

---

### **5. Searching**

#### 🔹 Linear Search

* **Description:** Scan elements one-by-one.
* **Time Complexity:** O(n)
* **Use case:** Small or unsorted datasets.

#### 🔹 Binary Search

* **Description:** Repeatedly divide the sorted array to search for the target.
* **Time Complexity:** O(log n)
* **Use case:** Sorted arrays/lists.

```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

#### 🔹 Ternary Search

* **Description:** Used in unimodal functions — splits array into three parts.
* **Time Complexity:** O(log₃ n)
* **Use case:** Optimization problems (e.g., find max value in unimodal array).

---

### 🆕 Binary Search on Answer

* **Description:** Use binary search over the **range of possible answers** (not array index).
* **Examples:**

  * Minimum number of pages allocation.
  * Koko eating bananas.
  * Allocate minimum max distance (e.g., aggressive cows problem).

---

### 🆕 Meet in the Middle

* **Description:** Split problem into two halves, compute all combinations for both, and merge results.
* **Use case:** When brute force is too slow (especially with 2^N complexity).
* **Example problem:** Subset sum where `n ≤ 40`.

```python
# Meet in the Middle – Subset Sum Example (simplified)
def meet_in_middle(nums, target):
    from itertools import combinations

    def get_sums(arr):
        sums = []
        for r in range(len(arr)+1):
            for comb in combinations(arr, r):
                sums.append(sum(comb))
        return sums

    n = len(nums)
    left = get_sums(nums[:n//2])
    right = get_sums(nums[n//2:])
    right_set = set(right)

    for s in left:
        if target - s in right_set:
            return True
    return False
```

---

### 🆕 Search in Rotated Sorted Array

* **Problem:** A rotated sorted array still allows O(log n) search with adjusted binary logic.
* **Logic:** One side is always sorted — compare target with bounds to decide which side to search.

```python
def search_rotated(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
```

---

Here’s your enhanced **Sorting** section with all classical and advanced additions, explained clearly and concisely:

---

### **6. Sorting**

#### 🔹 Bubble Sort

* **Idea:** Repeatedly swap adjacent elements if they’re in the wrong order.
* **Time Complexity:** O(n²)
* **Use case:** Educational/introductory purposes only.

#### 🔹 Selection Sort

* **Idea:** Repeatedly select the smallest element and put it at the beginning.
* **Time Complexity:** O(n²)

#### 🔹 Insertion Sort

* **Idea:** Build the sorted array one item at a time.
* **Time Complexity:** O(n²), but good for **nearly sorted** data.

---

### 🔹 Merge Sort

* **Divide and conquer** technique.
* **Time Complexity:** O(n log n)
* **Stable sort**, suitable for linked lists.

---

### 🔹 Quick Sort

* **Idea:** Pick pivot, partition array around it.
* **Time Complexity:**

  * Average: O(n log n)
  * Worst: O(n²) (when poorly balanced)
* **In-place**, but not stable.

---

### 🔹 Counting Sort

* **Non-comparison-based** sorting.
* Best for **small range integers**.
* **Time Complexity:** O(n + k), where k = range.

---

### 🔹 Radix Sort

* Sort numbers digit by digit using **Counting Sort** as a subroutine.
* **Time Complexity:** O(nk) where k = max number of digits.

---

### 🔹 Heap Sort

* Use a **Heap (Priority Queue)** to sort.
* **Time Complexity:** O(n log n)
* **In-place**, not stable.

---

### 🔹 Bucket Sort

* Divide elements into buckets and sort each bucket individually (using another sort).
* Works well when input is **uniformly distributed**.

---

### 🔹 Tim Sort

* Python's in-built sort (`sorted()` and `.sort()`).
* Combines **Merge Sort + Insertion Sort**.
* **Time Complexity:** O(n log n)
* **Stable** and extremely optimized for real-world data.

---

### 🆕 Custom Comparator Sorting

* Sort complex data (like tuples, objects) by writing custom logic.

```python
# Sort by second element in a list of tuples
arr = [(1, 3), (2, 2), (3, 1)]
arr.sort(key=lambda x: x[1])  # [(3, 1), (2, 2), (1, 3)]
```

* Can also use `functools.cmp_to_key` for complex comparisons (like custom classes).

---

### 🆕 Sort Colors (Dutch National Flag Problem – Leetcode 75)

* Problem: Sort array of 0s, 1s, and 2s in-place.
* Use **three pointers**: low, mid, high.

```python
def sortColors(nums):
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
```

---


Here’s your complete and enriched **Linked List** section with all classical and advanced patterns:

---

### **7. Linked List**

#### 🔹 Singly Linked List

* Nodes have a value and a reference to the next node.
* Basic operations: insert, delete, traverse.

#### 🔹 Doubly Linked List

* Each node has a `prev` and `next` pointer.
* Enables bidirectional traversal.
* Useful for **LRU Cache**, **Deque** operations.

#### 🔹 Circular Linked List

* Last node points back to the head.
* Useful for **buffered tasks** (like round-robin scheduling).

---

### 🔹 Reverse Linked List

* **Iterative Approach:**

```python
def reverseList(head):
    prev = None
    while head:
        next_node = head.next
        head.next = prev
        prev = head
        head = next_node
    return prev
```

---

### 🔹 Detect Loop (Floyd’s Cycle Detection / Tortoise & Hare)

* Two pointers: slow and fast.
* If they ever meet → cycle detected.
* To find the **start of the loop**, reset one pointer to head and move both one step at a time.

---

### 🔹 Merge Two Sorted Lists

* Merge two sorted LLs into one.
* Use **dummy node** approach.

---

### 🔹 Intersection Point of Two LLs

* Use two pointers, switch to the other list when reaching the end.
* They’ll meet at the intersection or end (`None`).

---

### 🆕 Copy List with Random Pointers

* Each node has an extra `random` pointer to any node or `None`.
* Three steps:

  1. Clone nodes & insert in between original nodes.
  2. Set `random` pointers.
  3. Separate the cloned list.

```python
def copyRandomList(head):
    if not head:
        return None

    # Step 1: Clone nodes
    curr = head
    while curr:
        new = Node(curr.val)
        new.next = curr.next
        curr.next = new
        curr = new.next

    # Step 2: Assign random pointers
    curr = head
    while curr:
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next

    # Step 3: Separate the two lists
    old, new = head, head.next
    new_head = head.next
    while old:
        old.next = old.next.next
        if new.next:
            new.next = new.next.next
        old = old.next
        new = new.next

    return new_head
```

---

### 🆕 Reorder Linked List

* Given `1 → 2 → 3 → 4 → 5`, reorder to `1 → 5 → 2 → 4 → 3`.
* Steps:

  1. Find middle.
  2. Reverse second half.
  3. Merge two halves.

---

### 🆕 Add Two Numbers (as Linked List)

* Input: Two LLs where digits are stored in **reverse** order.
* Add digit-by-digit using a dummy head and carry.

```python
def addTwoNumbers(l1, l2):
    dummy = curr = ListNode(0)
    carry = 0
    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        carry, out = divmod(v1 + v2 + carry, 10)
        curr.next = ListNode(out)
        curr = curr.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next
```

---

Here’s your structured and enhanced **Stack** section with code-friendly explanations and top interview patterns:

---

### **8. Stack**

#### 🔹 Stack Using List / Deque

* Python Lists support `.append()` and `.pop()` for stack behavior.
* For faster operations, `collections.deque` is preferred.

```python
from collections import deque
stack = deque()
stack.append(10)
stack.pop()
```

---

### 🔹 Infix, Prefix, Postfix

* **Infix**: `(a + b)` — human-readable
* **Prefix**: `+ a b`
* **Postfix**: `a b +` — easiest to evaluate using a stack.

**Postfix Evaluation Example:**

```python
def eval_postfix(tokens):
    stack = []
    for t in tokens:
        if t.isdigit():
            stack.append(int(t))
        else:
            b = stack.pop()
            a = stack.pop()
            stack.append(eval(f"{a}{t}{b}"))
    return stack[0]
```

---

### 🔹 Valid Parentheses

* Use a stack to match opening brackets with closing ones.

```python
def isValid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for ch in s:
        if ch in mapping:
            top = stack.pop() if stack else '#'
            if mapping[ch] != top:
                return False
        else:
            stack.append(ch)
    return not stack
```

---

### 🔹 Stock Span

* For each day, find the number of days before it with a lower stock price.
* Use a monotonic **decreasing** stack.

---

### 🔹 Next Greater / Smaller Element

* Use a **monotonic stack** pattern.
* Traverse **right-to-left** for Next Greater Right.

```python
def nextGreaterElements(nums):
    stack = []
    res = [-1] * len(nums)
    for i in range(len(nums)-1, -1, -1):
        while stack and stack[-1] <= nums[i]:
            stack.pop()
        if stack:
            res[i] = stack[-1]
        stack.append(nums[i])
    return res
```

---

### 🆕 Min Stack

* Support `getMin()` in constant time.
* Maintain a separate stack for min values.

```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(min_val)

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]
```

---

### 🆕 Largest Rectangle in Histogram

* Monotonic increasing stack.
* Key idea: When current bar is smaller, calculate area with previous bar as height.

```python
def largestRectangleArea(heights):
    stack = []
    max_area = 0
    heights.append(0)  # sentinel

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area
```

---

### 🆕 Asteroid Collision

* Stack-based simulation of collisions.
* Compare left-moving with top of the stack.

```python
def asteroidCollision(asteroids):
    stack = []
    for a in asteroids:
        while stack and a < 0 < stack[-1]:
            if stack[-1] < -a:
                stack.pop()
                continue
            elif stack[-1] == -a:
                stack.pop()
            break
        else:
            stack.append(a)
    return stack
```

---


Here’s the fully structured and enhanced **Queue** section with important patterns and real-world problems:

---

### **9. Queue**

#### 🔹 Queue Using List / Deque

* **Basic Queue**: Use `collections.deque` for O(1) enqueue/dequeue.

```python
from collections import deque
q = deque()
q.append(1)    # enqueue
q.popleft()    # dequeue
```

---

### 🔹 Circular Queue

* A fixed-size queue where rear wraps around to the front.
* Used in memory-efficient designs (e.g., OS buffer handling).

```python
class MyCircularQueue:
    def __init__(self, k):
        self.q = [None]*k
        self.head = self.tail = -1
        self.k = k

    def enQueue(self, val):
        if self.isFull(): return False
        if self.isEmpty(): self.head = 0
        self.tail = (self.tail + 1) % self.k
        self.q[self.tail] = val
        return True

    def deQueue(self):
        if self.isEmpty(): return False
        if self.head == self.tail:
            self.head = self.tail = -1
        else:
            self.head = (self.head + 1) % self.k
        return True

    def isEmpty(self): return self.head == -1
    def isFull(self): return (self.tail + 1) % self.k == self.head
```

---

### 🔹 Priority Queue (Min/Max Heap)

* Built-in: `heapq` (Python supports **min-heap** by default)

```python
import heapq
pq = []
heapq.heappush(pq, 3)
heapq.heappop(pq)
```

* For Max-Heap: Push negatives: `heapq.heappush(pq, -val)`

---

### 🔹 Deque (Double-Ended Queue)

* Efficient push/pop from both ends.
* Used in **Sliding Window**, **Palindromic checks**, etc.

```python
from collections import deque
d = deque()
d.append(1)         # right
d.appendleft(2)     # left
d.pop()
d.popleft()
```

---

### 🔹 Sliding Window Maximum

* Maintain a deque that stores **indices** of useful elements in the window.
* Monotonic decreasing deque.

```python
def maxSlidingWindow(nums, k):
    q = deque()
    res = []
    for i in range(len(nums)):
        while q and q[0] <= i - k:
            q.popleft()
        while q and nums[q[-1]] < nums[i]:
            q.pop()
        q.append(i)
        if i >= k - 1:
            res.append(nums[q[0]])
    return res
```

---

### 🆕 First Non-Repeating Character in Stream

* Use a queue to maintain order, and a frequency array to track counts.

```python
from collections import deque, defaultdict

def firstNonRepeating(stream):
    q = deque()
    freq = defaultdict(int)
    res = []

    for ch in stream:
        freq[ch] += 1
        q.append(ch)
        while q and freq[q[0]] > 1:
            q.popleft()
        res.append(q[0] if q else '#')

    return ''.join(res)
```

---

### 🆕 Rotten Oranges (Multi-Source BFS)

* Grid-based BFS from **multiple starting points** (all rotten oranges).
* Use queue to simulate time units (levels of BFS).

```python
from collections import deque

def orangesRotting(grid):
    rows, cols = len(grid), len(grid[0])
    q = deque()
    fresh = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                q.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh += 1

    time = 0
    while q:
        r, c, t = q.popleft()
        for dr, dc in [(0,1),(1,0),(-1,0),(0,-1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                q.append((nr, nc, t+1))
        time = max(time, t)

    return time if fresh == 0 else -1
```

---

Here’s the complete and upgraded **Trees** section, structured for clarity and real-world application, including your 🆕 additions:

---

### **10. Trees**

---

#### 🌳 **Binary Tree Basics**

* Nodes with up to 2 children.
* **Height**: Max depth.
* **Depth**: Distance from root to node.
* Common representations: Pointer-based or array (for heaps).

---

#### 🔄 **Tree Traversals**

* **Inorder (LNR)**: Left → Node → Right
* **Preorder (NLR)**: Node → Left → Right
* **Postorder (LRN)**: Left → Right → Node
* **Level Order**: BFS using queue.

---

#### 🌲 **Binary Search Tree (BST)**

* Left subtree < root < right subtree.
* Fast lookup, insertion, and deletion: O(log N) (avg).

---

#### ⚖️ **AVL Tree**

* Self-balancing BST.
* Maintains balance factor: `|height(left) - height(right)| ≤ 1`

---

#### 📊 **Segment Tree**

* For **range queries** like sum, min, max.
* Build: O(N), Query/Update: O(log N)

---

#### 📈 **Fenwick Tree (Binary Indexed Tree)**

* Optimized structure for **prefix sums**.
* Space-efficient alternative to Segment Tree.
* Update: O(log N), Query: O(log N)

---

#### 🔗 **Lowest Common Ancestor (LCA)**

* Find common ancestor of two nodes.
* Techniques:

  * DFS + parent map
  * Binary Lifting (for multiple queries)

---

#### 📏 **Diameter of Tree**

* Longest path between any two nodes in a tree.
* Usually solved via two DFS or recursive height-based strategy.

---

#### 🧱 **Serialize & Deserialize Tree**

* Convert tree → string & back (used in databases, storage).
* Techniques:

  * BFS string
  * Preorder with null markers

---

### 🆕 **Vertical & Diagonal Traversals**

* **Vertical Order**: Group nodes column-wise (use map with BFS).
* **Diagonal Order**: Use modified BFS where right stays same diagonal.

```python
# Vertical Traversal (BFS)
def verticalTraversal(root):
    from collections import defaultdict, deque
    q = deque([(root, 0)])
    col_map = defaultdict(list)
    while q:
        node, col = q.popleft()
        if node:
            col_map[col].append(node.val)
            q.append((node.left, col - 1))
            q.append((node.right, col + 1))
    return [col_map[x] for x in sorted(col_map)]
```

---

### 🆕 **Morris Inorder Traversal (O(1) Space)**

* Threaded binary tree (no stack, no recursion).
* Changes tree structure temporarily.

```python
def morrisInorder(root):
    curr = root
    while curr:
        if curr.left is None:
            print(curr.val)
            curr = curr.right
        else:
            pred = curr.left
            while pred.right and pred.right != curr:
                pred = pred.right
            if pred.right is None:
                pred.right = curr
                curr = curr.left
            else:
                pred.right = None
                print(curr.val)
                curr = curr.right
```

---

### 🆕 **Tree to DLL Conversion**

* Convert binary tree to doubly linked list (inorder-preserved).
* In-place, using recursion or stack.

```python
def treeToDLL(root):
    def inorder(node):
        nonlocal prev, head
        if not node: return
        inorder(node.left)
        if prev:
            prev.right = node
            node.left = prev
        else:
            head = node
        prev = node
        inorder(node.right)
    
    prev = head = None
    inorder(root)
    return head
```

---

### 🆕 **Kth Smallest / Largest in BST**

* Inorder traversal gives **sorted order**.
* Stop at k-th node.

```python
def kthSmallest(root, k):
    stack = []
    while root or stack:
        while root:
            stack.append(root)
            root = root.left
        root = stack.pop()
        k -= 1
        if k == 0:
            return root.val
        root = root.right
```

---


Here’s the full breakdown of **Heaps**, including your 🆕 additions:

---

### **11. Heaps**

---

#### 📚 **Core Concepts**

* **Heap**: A complete binary tree-based data structure.

  * **Min Heap**: Parent node ≤ child nodes.
  * **Max Heap**: Parent node ≥ child nodes.
* Commonly implemented with arrays:

  * Left Child: `2*i + 1`
  * Right Child: `2*i + 2`
  * Parent: `(i - 1) // 2`
* Python’s `heapq` module → **Min Heap by default**

  * Use negative values for Max Heap.

---

#### ⚙️ **Operations**

* **Heapify**: Convert list into a valid heap (O(n)).
* **Push/Pop**: O(log n).
* **Peek (Top element)**: O(1).

---

#### 🧠 **Applications**

1. **Top K Elements**

   * Use a Min Heap of size `k` to track top `k` largest/smallest.
   * `heapq.heappushpop()` for efficiency.

2. **Median in Data Stream**

   * Use two heaps:

     * Max Heap for left half.
     * Min Heap for right half.
   * Keep heaps balanced to get O(1) median.

---

### 🆕 **Merge K Sorted Lists**

* Use a Min Heap to merge k sorted linked lists/arrays efficiently.

```python
import heapq
def mergeKLists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    
    dummy = tail = ListNode(0)
    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    
    return dummy.next
```

---

### 🆕 **Reorganize String using Heap**

* Goal: No two adjacent characters are the same.
* Use a Max Heap with character frequencies.
* Greedily place the most frequent character first.

```python
from collections import Counter
import heapq

def reorganizeString(s):
    freq = Counter(s)
    max_heap = [(-count, char) for char, count in freq.items()]
    heapq.heapify(max_heap)

    prev = (0, "")
    result = []

    while max_heap:
        count, char = heapq.heappop(max_heap)
        result.append(char)

        if prev[0] < 0:
            heapq.heappush(max_heap, prev)
        
        prev = (count + 1, char)  # decrease count

    return "".join(result) if len(result) == len(s) else ""
```

---

✅ **Real-World Analogy**:
Heaps are perfect when you need quick access to the highest or lowest item — like leaderboards, priority queues in OS schedulers, or search engine auto-suggestions.

---


Here’s your detailed and updated breakdown for **12. Tries**, including 🆕 additions like AutoComplete System and XOR Trie:

---

### **12. Tries (Prefix Trees)**

---

#### 📚 **Core Concepts**

* A **Trie** is a tree-like data structure used to efficiently store and retrieve strings, especially useful for prefix-based operations.
* Each node represents a character.
* Root node is empty; each path from root to leaf forms a word or prefix.

---

#### 🔨 **Basic Operations**

1. **Insert**

   * Add a word by traversing or creating nodes for each character.

2. **Search**

   * Check if a word exists in the trie.

3. **Prefix Search**

   * Check if any word in the trie starts with a given prefix.

4. **Delete**

   * Recursively delete nodes if they are no longer needed after removing a word.

---

#### ✅ **Use Cases**

* Auto-complete
* Spell checker
* IP routing
* Word games like Boggle or Scrabble
* Longest common prefix problems

---

### 🧪 **Example: Basic Trie**

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end_of_word = True

    def search(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return curr.is_end_of_word

    def startsWith(self, prefix):
        curr = self.root
        for ch in prefix:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return True
```

---

### 🆕 **AutoComplete System (Trie + Heap / Frequency Map)**

> Input: stream of characters
> Output: top N suggestions based on frequency and prefix

* Use Trie for prefix search
* Use HashMap to store frequency
* Use Min Heap to sort top N suggestions

**Applications**: Google Search, IDE IntelliSense, ChatGPT prompts

---

### 🆕 **XOR Trie – Max XOR Pair**

> Given a list of integers, find the maximum XOR of any two numbers.

* Build a binary trie (0s and 1s).
* Greedily try to go opposite at each bit level to maximize XOR.

```python
class TrieNode:
    def __init__(self):
        self.children = {}

def insert(root, num):
    node = root
    for i in reversed(range(32)):
        bit = (num >> i) & 1
        if bit not in node.children:
            node.children[bit] = TrieNode()
        node = node.children[bit]

def find_max_xor(root, num):
    node = root
    max_xor = 0
    for i in reversed(range(32)):
        bit = (num >> i) & 1
        toggled_bit = 1 - bit
        if toggled_bit in node.children:
            max_xor |= (1 << i)
            node = node.children[toggled_bit]
        else:
            node = node.children.get(bit, TrieNode())
    return max_xor

def findMaximumXOR(nums):
    root = TrieNode()
    max_result = 0
    for num in nums:
        insert(root, num)
        max_result = max(max_result, find_max_xor(root, num))
    return max_result
```

---

### ✅ Summary

| Feature             | Application                                  |
| ------------------- | -------------------------------------------- |
| Insert / Search     | Word storage, Spell Check                    |
| Prefix Match        | Autocomplete, Dictionary suggestions         |
| Delete              | Memory cleanup, Remove word                  |
| XOR Trie            | Bit-level optimization, Maximum XOR problems |
| AutoComplete System | Search engines, IDEs, Chat apps              |

---


Here’s the detailed breakdown for **13. Graphs** with your requested topics plus the new advanced additions:

---

### **13. Graphs**

---

#### 📚 **Core Concepts**

* **Graph:** Collection of nodes (vertices) connected by edges.
* Can be **Directed** or **Undirected**.
* Can be **Weighted** or **Unweighted**.
* Representations:

  * **Adjacency Matrix:** 2D array, O(V²) space
  * **Adjacency List:** Array/List of neighbors, O(V+E) space (preferred for sparse graphs)

---

#### 🔨 **Basic Algorithms**

* **BFS (Breadth-First Search)**

  * Level order traversal of graph.
  * Finds shortest path in unweighted graphs.

* **DFS (Depth-First Search)**

  * Explores as far as possible along each branch before backtracking.
  * Used for cycle detection, connectivity.

* **Topological Sort**

  * Linear ordering of vertices for Directed Acyclic Graphs (DAGs).
  * Uses DFS or Kahn’s algorithm (BFS).

* **Cycle Detection**

  * Undirected: DFS with parent check.
  * Directed: DFS with recursion stack.

* **Connected Components**

  * Number of disconnected subgraphs.
  * Use DFS/BFS on all nodes.

* **Bipartite Check**

  * Graph coloring using 2 colors.
  * BFS/DFS to check if graph is 2-colorable.

---

#### 🧮 **Shortest Paths**

* **Dijkstra’s Algorithm**

  * Single source shortest path for graphs with non-negative weights.
  * Uses min-priority queue (heap).

* **Bellman-Ford Algorithm**

  * Handles graphs with negative weights.
  * Detects negative weight cycles.

* **Floyd-Warshall Algorithm**

  * All pairs shortest path.
  * Uses dynamic programming, O(V³) time.

---

#### 🌳 **Minimum Spanning Tree (MST)**

* **Prim’s Algorithm**

  * Greedy MST algorithm starting from any node.
  * Uses min-heap to pick edges with minimum weight.

* **Kruskal’s Algorithm**

  * Sort edges by weight, add edges if they don’t form a cycle.
  * Uses **Union-Find** to detect cycles.

---

#### 🔗 **Disjoint Set Union (Union-Find)**

* Data structure to efficiently perform union and find operations.
* Optimizations:

  * **Union by Rank/Size**
  * **Path Compression**

---

### 🆕 **Advanced Topics**

---

#### **Tarjan’s Algorithm (Bridges & Articulation Points)**

* Finds critical edges (bridges) and vertices (articulation points).
* Uses DFS with timestamps (discovery time and low time).
* Critical for network reliability, fault tolerance.

---

#### **DSU with Union by Rank & Path Compression**

* Union-Find implementation optimized for almost constant time queries.
* Useful in MST, connectivity, and dynamic graph problems.

---

### 🧪 **Example: Basic DFS**

```python
def dfs(graph, start, visited):
    visited.add(start)
    print(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

graph = {
    0: [1,2],
    1: [0,3],
    2: [0,3],
    3: [1,2]
}
visited = set()
dfs(graph, 0, visited)
```

---

### 🧪 **Example: Union-Find**

```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0]*n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX == rootY:
            return False
        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1
        return True
```

---

### ✅ Summary Table

| Topic                                    | Use Case / Application                              |
| ---------------------------------------- | --------------------------------------------------- |
| BFS / DFS                                | Traversal, Connectivity, Shortest Path (unweighted) |
| Topological Sort                         | Scheduling tasks, dependency resolution             |
| Cycle Detection                          | Deadlock detection, graph validity                  |
| Dijkstra / Bellman-Ford / Floyd-Warshall | Shortest path in weighted graphs                    |
| Prim / Kruskal (MST)                     | Network design, clustering                          |
| Union-Find                               | Dynamic connectivity, Kruskal’s algorithm           |
| Tarjan’s Algorithm                       | Critical connections, network reliability           |

---


###Here’s the detailed outline for **14. Backtracking**, including your new additions:

---

### **14. Backtracking**

---

#### 📚 **Core Concepts**

* Backtracking is a general algorithm for finding all (or some) solutions to computational problems, notably constraint satisfaction problems.
* It incrementally builds candidates to the solutions and abandons a candidate ("backtracks") as soon as it determines that the candidate cannot possibly lead to a valid solution.

---

#### 🔨 **Common Backtracking Problems**

* **Subsets (Power Set)**

  * Generate all possible subsets of a set.
  * Example: `[1,2]` → `[], [1], [2], [1,2]`

* **Permutations**

  * Generate all possible orderings of a set.
  * Example: `[1,2]` → `[1,2], [2,1]`

* **N-Queens**

  * Place N queens on an N×N chessboard so that no two queens threaten each other.
  * Classic constraint satisfaction.

* **Sudoku Solver**

  * Fill a 9×9 grid so that every row, column, and 3×3 sub-box contains digits 1-9.
  * Uses backtracking to try numbers and backtrack on conflicts.

* **Word Search**

  * Find if a given word exists in a 2D grid of letters by moving horizontally or vertically.

---

#### 🆕 **New Additions**

* **Combination Sum**

  * Find all unique combinations of numbers that sum up to a target.
  * Numbers can be reused.
  * Example: `candidates = [2,3,6,7], target = 7 → [[7],[2,2,3]]`

* **Palindrome Partitioning**

  * Partition a string such that every substring is a palindrome.
  * Find all possible palindrome partitionings.

---

### 🧪 **Example: Backtracking Template (Subsets)**

```python
def backtrack(start, path, nums, result):
    result.append(path[:])  # Add a copy of current path
    for i in range(start, len(nums)):
        path.append(nums[i])         # Choose
        backtrack(i+1, path, nums, result)  # Explore
        path.pop()                  # Un-choose (backtrack)

nums = [1, 2, 3]
result = []
backtrack(0, [], nums, result)
print(result)
```

---

### 🧪 **Example: N-Queens (Partial)**

```python
def is_valid(board, row, col):
    for i in range(row):
        if board[i] == col or \
           board[i] - i == col - row or \
           board[i] + i == col + row:
            return False
    return True

def solve_n_queens(row, board, n, solutions):
    if row == n:
        solutions.append(board[:])
        return
    for col in range(n):
        if is_valid(board, row, col):
            board[row] = col
            solve_n_queens(row+1, board, n, solutions)
            board[row] = -1

n = 4
board = [-1]*n
solutions = []
solve_n_queens(0, board, n, solutions)
print(solutions)  # Each solution is a list of column positions for queens
```

---

### ✅ Summary Table

| Problem                 | Key Idea / Constraints                          |
| ----------------------- | ----------------------------------------------- |
| Subsets                 | Include or exclude each element                 |
| Permutations            | Choose each unused element in order             |
| N-Queens                | Place queens row by row without conflicts       |
| Sudoku Solver           | Fill cells one by one; backtrack if invalid     |
| Word Search             | DFS on grid with backtracking                   |
| Combination Sum         | Try each candidate repeatedly to hit target sum |
| Palindrome Partitioning | Partition string only at palindromic substrings |

---

Here’s the detailed structured outline for **15. Dynamic Programming (DP)** with your requested additions:

---

### **15. Dynamic Programming (DP)**

---

#### 📚 **Core Concepts**

* DP is a method to solve problems by breaking them down into overlapping subproblems, solving each subproblem once, and storing their results — to avoid redundant work.
* Two main approaches:

  * **Memoization (Top-Down):** Recursive with caching.
  * **Tabulation (Bottom-Up):** Iterative filling of DP table.
* Key to DP: Identify state and state transition.

---

#### 🔨 **DP Categories**

* **1D DP:**
  Linear DP problems, often on arrays or sequences.
  *Example:* Fibonacci, Kadane’s Algorithm (max subarray sum).

* **2D DP:**
  Problems involving grids, matrices, or two parameters.
  *Example:* Unique paths in grid, edit distance.

* **DP on Subsequences:**
  Problems on sequences where we consider subsequences.
  *Example:* Longest Increasing Subsequence (LIS), Longest Common Subsequence (LCS).

* **DP on Strings:**
  Problems involving string manipulations.
  *Example:* Palindrome partitioning, edit distance, regular expression matching.

* **DP on Trees:**
  Problems on trees, using recursion + DP.
  *Example:* Tree diameter, subtree sums, weighted tree problems.

* **DP on Grids:**
  Finding paths, ways to move in grids with constraints.
  *Example:* Number of ways to reach bottom-right from top-left.

* **DP with Bitmasking:**
  State compression for subsets, especially when handling sets of elements.
  *Example:* Traveling Salesman Problem (TSP), set partitioning.

---

#### 🆕 **New Additions**

* **Matrix Chain Multiplication:**
  Find optimal way to parenthesize matrix multiplication to minimize cost.

* **Space Optimized DP:**
  Reduce DP table size by reusing space when possible (e.g., rolling arrays).

* **DP Patterns Practice:**
  Recognizing common DP patterns:

  * 0/1 Knapsack
  * Unbounded Knapsack
  * Partition Problems
  * Coin Change
  * Subset Sum
  * Partition Equal Subset Sum

---

### 🧪 **Example: Memoization (Fibonacci)**

```python
def fib(n, memo={}):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n-1, memo) + fib(n-2, memo)
    return memo[n]

print(fib(10))  # Output: 55
```

---

### 🧪 **Example: Tabulation (Knapsack)**

```python
def knapsack(weights, values, W):
    n = len(weights)
    dp = [[0]*(W+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for w in range(1, W+1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][W]

print(knapsack([1,2,3], [10,15,40], 5))  # Output: 55
```

---

### ✅ Summary Table

| DP Topic                    | Key Idea / Example                        |
| --------------------------- | ----------------------------------------- |
| 1D DP                       | Fibonacci, Kadane’s Algorithm             |
| 2D DP                       | Grid paths, Edit Distance                 |
| DP on Subsequences          | LIS, LCS                                  |
| DP on Strings               | Palindromic Substrings, Regex Matching    |
| DP on Trees                 | Tree DP for subtree problems              |
| DP on Grids                 | Unique paths, obstacles                   |
| DP with Bitmasking          | TSP, set coverage                         |
| Matrix Chain Multiplication | Optimal matrix parenthesization           |
| Space Optimized DP          | Using rolling arrays to save space        |
| DP Patterns Practice        | Knapsack variants, Coin Change, Partition |

---



Here’s a detailed structured outline for **16. Greedy Algorithms** with your requested new topics included:

---

### **16. Greedy Algorithms**

---

#### 📚 **Core Concepts**

* Greedy algorithms make a sequence of choices, each locally optimal, aiming for a global optimum.
* Works when the problem has **greedy-choice property** and **optimal substructure**.
* Typically faster and simpler than DP but doesn’t work for all problems.

---

#### 🔨 **Classic Greedy Problems**

* **Activity Selection:**
  Select the maximum number of non-overlapping activities given start and finish times.

* **Fractional Knapsack:**
  Maximize value by taking fractions of items with given weights and values (greedy by value/weight ratio).

* **Job Sequencing:**
  Schedule jobs with deadlines and profits to maximize profit.

* **Huffman Encoding:**
  Build optimal prefix-free binary codes to minimize encoding length (used in compression).

* **Interval Problems:**
  Problems involving intervals like merging intervals, finding minimum number of rooms, etc.

---

#### 🆕 **New Additions**

* **Jump Game:**
  Check if you can jump to the last index of the array by jumping according to values (greedy max reach).

* **Gas Station:**
  Find a starting gas station index to complete a circular route (greedy balance of gas and cost).

* **Greedy vs DP Comparison:**
  Discuss when greedy works and when DP is needed, with examples to clarify boundaries.

---

### 🧪 **Example: Activity Selection**

```python
def activity_selection(start, finish):
    n = len(start)
    activities = sorted(zip(start, finish), key=lambda x: x[1])
    count = 1
    last_finish = activities[0][1]
    for i in range(1, n):
        if activities[i][0] >= last_finish:
            count += 1
            last_finish = activities[i][1]
    return count

start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]
print(activity_selection(start, finish))  # Output: 4
```

---

### 🧪 **Example: Jump Game**

```python
def can_jump(nums):
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + jump)
    return True

print(can_jump([2,3,1,1,4]))  # Output: True
print(can_jump([3,2,1,0,4]))  # Output: False
```

---

### 🧪 **Example: Gas Station**

```python
def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    start = total = tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start

gas = [1,2,3,4,5]
cost = [3,4,5,1,2]
print(can_complete_circuit(gas, cost))  # Output: 3
```

---

### ✅ Summary Table

| Greedy Problem          | Key Idea / Example                              |
| ----------------------- | ----------------------------------------------- |
| Activity Selection      | Choose activity with earliest finish time       |
| Fractional Knapsack     | Take max value/weight fractions                 |
| Job Sequencing          | Schedule jobs before deadlines with max profit  |
| Huffman Encoding        | Build binary tree with min weighted path length |
| Interval Problems       | Merge intervals, min rooms                      |
| Jump Game               | Max reachable index from each position          |
| Gas Station             | Find start point with net positive gas          |
| Greedy vs DP Comparison | Understand when greedy suffices vs DP needed    |

---

Here’s a detailed structured outline for **17. Bit Manipulation** with your new topics included:

---

### **17. Bit Manipulation**

---

#### 📚 **Core Concepts**

* Bitwise operators: AND (&), OR (|), XOR (^), NOT (\~), Left Shift (<<), Right Shift (>>)
* Understanding binary representation of numbers
* Common bit tricks for optimization and solving problems efficiently

---

#### 🔨 **Classic Problems & Techniques**

* **Count Set Bits:**
  Count the number of 1’s in the binary representation of a number.

* **Power of Two:**
  Check if a number is a power of two using `(n & (n-1)) == 0`.

* **XOR Tricks:**

  * XOR of a number with itself is 0
  * XOR of a number with 0 is the number itself
  * Useful for finding unique elements or pairs

* **Bitmasking in Dynamic Programming:**
  Use bits to represent subsets, states, or combinations (often in problems involving subsets or combinatorial DP).

---

#### 🆕 **New Additions**

* **Max XOR of Two Numbers:**
  Given an array, find two numbers that produce the maximum XOR value.

* **Find Missing Number Using XOR:**
  Given an array of n-1 numbers from 1 to n, find the missing number using XOR properties.

---

### 🧪 **Example: Count Set Bits**

```python
def count_set_bits(n):
    count = 0
    while n:
        n &= (n - 1)  # Drops the lowest set bit
        count += 1
    return count

print(count_set_bits(13))  # Output: 3 (1101)
```

---

### 🧪 **Example: Power of Two**

```python
def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0

print(is_power_of_two(16))  # True
print(is_power_of_two(18))  # False
```

---

### 🧪 **Example: Find Missing Number Using XOR**

```python
def find_missing_number(arr, n):
    xor_all = 0
    xor_arr = 0

    for i in range(1, n+1):
        xor_all ^= i

    for num in arr:
        xor_arr ^= num

    return xor_all ^ xor_arr

arr = [1, 2, 4, 6, 3, 7, 8]
n = 8
print(find_missing_number(arr, n))  # Output: 5
```

---

### 🧪 **Example: Max XOR of Two Numbers**

Using a Trie (prefix tree) approach for efficient max XOR pair:

```python
class TrieNode:
    def __init__(self):
        self.children = {}

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, num):
        node = self.root
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]

    def find_max_xor(self, num):
        node = self.root
        max_xor = 0
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            toggled_bit = 1 - bit
            if toggled_bit in node.children:
                max_xor |= (1 << i)
                node = node.children[toggled_bit]
            else:
                node = node.children.get(bit)
        return max_xor

def max_xor_pair(nums):
    trie = Trie()
    max_xor = 0
    for num in nums:
        trie.insert(num)
    for num in nums:
        max_xor = max(max_xor, trie.find_max_xor(num))
    return max_xor

nums = [3, 10, 5, 25, 2, 8]
print(max_xor_pair(nums))  # Output: 28
```

---

### ✅ Summary Table

| Bit Manipulation Topic    | Description                                 |
| ------------------------- | ------------------------------------------- |
| Bitwise Operators         | AND, OR, XOR, NOT, shifts                   |
| Count Set Bits            | Count number of 1 bits in binary            |
| Power of Two              | Check if number is power of two             |
| XOR Tricks                | XOR properties for problem-solving          |
| Bitmasking DP             | Use bits to represent subsets or states     |
| Max XOR of Two Numbers    | Find pair in array maximizing XOR value     |
| Find Missing Number (XOR) | Use XOR to find missing element in sequence |

---


Here's a well-structured outline for **18. Sliding Window & Two Pointers** with your requested new topics:

---

### **18. Sliding Window & Two Pointers**

---

#### 🔑 **Core Concepts**

* **Fixed Window:**
  Sliding over the array/string with a fixed size window.

* **Variable Window:**
  Sliding window size changes dynamically based on conditions.

* **Two Pointers:**
  Using two indices moving at different speeds/directions to solve problems on arrays or strings efficiently.

---

#### 📚 **Classic Problems**

* **Maximum Sum Subarray:**
  Find the maximum sum of a subarray of fixed size `k` (also Kadane’s algorithm for max sum subarray of any size).

* **Longest Substring with K Distinct Characters:**
  Find the longest substring containing at most `k` distinct characters.

---

#### 🆕 **New Additions**

* **Longest Substring Without Repeating Characters:**
  Find the length of the longest substring without any repeating characters.

* **Minimum Window Substring:**
  Find the smallest substring in `S` that contains all characters of another string `T`.

---

### 🧪 **Example: Longest Substring Without Repeating Characters**

```python
def length_of_longest_substring(s):
    char_index_map = {}
    left = 0
    max_length = 0

    for right in range(len(s)):
        if s[right] in char_index_map and char_index_map[s[right]] >= left:
            left = char_index_map[s[right]] + 1
        char_index_map[s[right]] = right
        max_length = max(max_length, right - left + 1)

    return max_length

print(length_of_longest_substring("abcabcbb"))  # Output: 3 ("abc")
```

---

### 🧪 **Example: Minimum Window Substring**

```python
from collections import Counter

def min_window(s, t):
    if not s or not t:
        return ""

    dict_t = Counter(t)
    required = len(dict_t)

    left, right = 0, 0
    formed = 0
    window_counts = {}
    ans = float("inf"), None, None  # window length, left, right

    while right < len(s):
        character = s[right]
        window_counts[character] = window_counts.get(character, 0) + 1

        if character in dict_t and window_counts[character] == dict_t[character]:
            formed += 1

        while left <= right and formed == required:
            character = s[left]
            if right - left + 1 < ans[0]:
                ans = (right - left + 1, left, right)

            window_counts[character] -= 1
            if character in dict_t and window_counts[character] < dict_t[character]:
                formed -= 1
            left += 1

        right += 1

    return "" if ans[0] == float("inf") else s[ans[1]:ans[2] + 1]

print(min_window("ADOBECODEBANC", "ABC"))  # Output: "BANC"
```

---

### ✅ **Summary Table**

| Topic                             | Description                                        |
| --------------------------------- | -------------------------------------------------- |
| Fixed Window                      | Sliding window of fixed size                       |
| Variable Window                   | Window size dynamically adjusted                   |
| Two Pointers                      | Two indices to solve problems efficiently          |
| Maximum Sum Subarray              | Maximum sum for subarray of fixed/variable size    |
| Longest Substring with K Distinct | Longest substring with at most `k` distinct chars  |
| Longest Substring Without Repeat  | Longest substring with all unique characters       |
| Minimum Window Substring          | Smallest substring containing all chars of another |

---


Here’s a detailed and clear outline for **19. Mathematics** including the new topics you mentioned:

---

### **19. Mathematics**

---

#### 🔢 **Core Concepts**

* **GCD & LCM**

  * Greatest Common Divisor (Euclidean Algorithm)
  * Least Common Multiple using GCD

* **Prime Numbers**

  * Basic prime checks
  * **Sieve of Eratosthenes** for efficient prime generation

* **Modular Arithmetic**

  * Properties of modulo
  * Addition, subtraction, multiplication under modulo
  * Handling negative modulo

* **Fast Exponentiation**

  * Binary exponentiation (Exponentiation by squaring) for fast power calculations under modulo

* **Combinatorics**

  * Permutations, Combinations basics
  * Pascal’s Triangle
  * Binomial Coefficients

* **Factorials & Inverse**

  * Precompute factorials for fast nCr calculations
  * Modular inverse for division under modulo

---

#### 🆕 **New Additions**

* **Euler’s Totient Function (φ(n))**

  * Counts integers up to `n` that are coprime with `n`
  * Useful for RSA and modular arithmetic optimizations

* **Modular Inverse**

  * Find inverse `x` such that `(a * x) % m = 1`
  * Using Extended Euclidean Algorithm or Fermat’s Little Theorem (when modulo is prime)

* **Matrix Exponentiation**

  * Fast computation of large powers of matrices
  * Used in solving linear recurrences efficiently (e.g., Fibonacci in O(log n))

---

### 🧪 **Example Snippets**

**1. Fast Exponentiation (modular):**

```python
def mod_exp(base, exponent, mod):
    result = 1
    base %= mod
    while exponent > 0:
        if exponent & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exponent >>= 1
    return result

print(mod_exp(2, 10, 1000))  # Output: 24
```

---

**2. Euler’s Totient Function (using prime factorization):**

```python
def euler_totient(n):
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result

print(euler_totient(36))  # Output: 12
```

---

**3. Modular Inverse (using Extended Euclidean Algorithm):**

```python
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    gcd, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd, x, y

def mod_inverse(a, m):
    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        return None  # Inverse doesn't exist
    return x % m

print(mod_inverse(3, 11))  # Output: 4
```

---

**4. Matrix Exponentiation (Fibonacci example):**

```python
def mat_mult(A, B, mod):
    result = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                result[i][j] = (result[i][j] + A[i][k] * B[k][j]) % mod
    return result

def mat_pow(M, n, mod):
    result = [[1, 0], [0, 1]]  # Identity matrix
    base = M
    while n > 0:
        if n & 1:
            result = mat_mult(result, base, mod)
        base = mat_mult(base, base, mod)
        n >>= 1
    return result

def fib(n, mod=10**9+7):
    if n == 0:
        return 0
    F = [[1, 1], [1, 0]]
    Fn = mat_pow(F, n - 1, mod)
    return Fn[0][0]

print(fib(10))  # Output: 55
```

---

### ✅ **Summary Table**

| Topic                    | Description                                 |
| ------------------------ | ------------------------------------------- |
| GCD & LCM                | Euclidean Algorithm, LCM using GCD          |
| Prime Numbers            | Prime check, Sieve of Eratosthenes          |
| Modular Arithmetic       | Modulo properties & operations              |
| Fast Exponentiation      | Binary exponentiation under modulo          |
| Combinatorics            | Permutations, combinations, binomial coeff. |
| Factorials & Inverse     | Precompute factorials, modular inverse      |
| Euler’s Totient Function | Counts coprime numbers                      |
| Modular Inverse          | Extended Euclid & Fermat’s Little Theorem   |
| Matrix Exponentiation    | Fast matrix power for solving recurrences   |

---



Here’s a refined, clear outline for **20. Miscellaneous** with your new topics added:

---

### **20. Miscellaneous**

---

#### 🔄 **Interval & Data Structure Design**

* **Merge Intervals**

  * Combining overlapping intervals efficiently

* **Design Data Structures**

  * Custom implementations tailored for specific operations
  * Examples: LRU Cache, Randomized Set

* **LRU Cache**

  * Least Recently Used cache design using HashMap + Doubly Linked List

* **Median Finder**

  * Data structure to track the median in a dynamic data stream (using two heaps)

* **Randomized Set**

  * Data structure that supports insert, delete, and getRandom in average O(1) time

---

#### 📊 **Stacks & Sampling**

* **Monotonic Stack**

  * Stack maintaining elements in sorted order for problems like Next Greater Element

* **Reservoir Sampling**

  * Randomized algorithm to sample k items from a stream of unknown size

---

#### 🆕 **New Advanced Features**

* **AutoComplete System (Trie + Heap)**

  * Efficient prefix-based suggestions
  * Use Trie for prefix storage and Heap for top-k frequency suggestions

* **TinyURL Generator**

  * URL shortening using Base Conversion (e.g., Base62 encoding) + HashMap
  * Key features: encoding, decoding, collision avoidance

---

### 🧪 **Example Snippets**

**1. Merge Intervals (Python):**

```python
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for interval in intervals:
        if not merged or merged[-1][1] < interval[0]:
            merged.append(interval)
        else:
            merged[-1][1] = max(merged[-1][1], interval[1])
    return merged

print(merge_intervals([[1,3], [2,6], [8,10], [15,18]]))
# Output: [[1,6], [8,10], [15,18]]
```

---

**2. TinyURL Encoding (Base62):**

```python
import string

class TinyURL:
    chars = string.ascii_letters + string.digits
    base = len(chars)

    def __init__(self):
        self.url_map = {}
        self.counter = 1

    def encode(self, long_url):
        short_key = self._to_base62(self.counter)
        self.url_map[short_key] = long_url
        self.counter += 1
        return "http://tinyurl.com/" + short_key

    def decode(self, short_url):
        short_key = short_url.split('/')[-1]
        return self.url_map.get(short_key, "")

    def _to_base62(self, num):
        s = []
        while num > 0:
            s.append(self.chars[num % self.base])
            num //= self.base
        return "".join(reversed(s))

tiny = TinyURL()
short = tiny.encode("https://example.com/very/long/url")
print(short)
print(tiny.decode(short))
```

---

### ✅ **Summary Table**

| Topic                  | Description                                  |
| ---------------------- | -------------------------------------------- |
| Merge Intervals        | Combine overlapping intervals                |
| Design Data Structures | Implement LRU Cache, Randomized Set, etc.    |
| LRU Cache              | Cache eviction strategy with O(1) operations |
| Median Finder          | Track median dynamically with heaps          |
| Randomized Set         | Insert/delete/getRandom in O(1)              |
| Monotonic Stack        | Stack with elements in sorted order          |
| Reservoir Sampling     | Random sampling from unknown stream size     |
| AutoComplete System    | Trie + Heap for prefix search & suggestions  |
| TinyURL Generator      | URL shortener using base conversion & map    |

---

                                                ----- Work Done --------                                        