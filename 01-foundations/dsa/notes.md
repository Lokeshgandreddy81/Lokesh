Perfect, Lokesh. I’ll follow the exact **section and format structure** from your original PDF and insert the **enhancements and additions** directly within that format. This way, you can easily **update your copy** by replacing or adding only the new parts.

---

### ✅ **UPDATED | Core Areas Covered:**
```

Counting nodes shows exponential calls, explaining `O(2^n)` complexity.

---

    for num in num_set:
        if num - 1 not in num_set:  # start of sequence
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)

    return longest
```

#### 🆕 Group Anagrams
        key = ''.join(sorted(word))
        anagrams[key].append(word)
    return list(anagrams.values())
```

---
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
        next_node = head.next
        head.next = prev
        prev = head
        head = next_node
    return prev
```

---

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
        if t.isdigit():
            stack.append(int(t))
        else:
            b = stack.pop()
            a = stack.pop()
            stack.append(eval(f"{a}{t}{b}"))
    return stack[0]
```

---
    for ch in s:
---
# DSA Interview-Ready Notes: Applied Leverage Style

## 1. Foundations: Why DSA Matters in Interviews

- **Time/Space Complexity:** Know how your code scales. Use Big O to defend efficiency. Always state best, average, and worst case. Interviewers want to see you reason about tradeoffs, not just code.
- **Recursion vs Iteration:** Recursion is for divide-and-conquer and backtracking; iteration is for linear traversals. Always explain your base case and how you avoid stack overflow.
- **Mental Model:** Draw recursion trees for complex recursions. Use iteration for memory efficiency when possible.
        if ch in mapping:
            top = stack.pop() if stack else '#'
            if mapping[ch] != top:
                return False
```


* For each day, find the number of days before it with a lower stock price.

### 🔹 Next Greater / Smaller Element
```python
def nextGreaterElements(nums):
        while stack and stack[-1] <= nums[i]:
            stack.pop()
    return res
```
### 🆕 Min Stack

```python
class MinStack:

    def push(self, val):
        self.stack.append(val)
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
    def pop(self):
        self.stack.pop()
    def top(self):
        return self.stack[-1]
        return self.min_stack[-1]
```

### 🆕 Largest Rectangle in Histogram
* Key idea: When current bar is smaller, calculate area with previous bar as height.

    stack = []
    max_area = 0
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            max_area = max(max_area, height * width)
        stack.append(i)
```

---
* Compare left-moving with top of the stack.

```python
def asteroidCollision(asteroids):
    stack = []
    for a in asteroids:
        while stack and a < 0 < stack[-1]:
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

q.popleft()    # dequeue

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
#### 📈 **Fenwick Tree (Binary Indexed Tree)**

def verticalTraversal(root):

  * Use negative values for Max Heap.
#### 🧠 **Applications**


* Each node represents a character.
    def __init__(self):
def insert(root, num):
            node.children[bit] = TrieNode()

    # DSA Interview-Ready Notes (Applied Leverage Style)

    ---

    ## 1. Foundations & Mental Model
    - **Why DSA?**: Every interview tests your ability to reason about efficiency, tradeoffs, and code clarity. Mastering DSA means you can defend your approach, optimize under pressure, and recognize patterns instantly.
    - **Complexity**: Always state time/space (Big O). Know best, average, worst case. Use real code to justify claims.
    - **Recursion vs Iteration**: Use recursion for divide-and-conquer/backtracking; iteration for linear traversals. Draw recursion trees for clarity. Avoid stack overflow with base cases.
    - **Pattern Recognition**: Map problems to patterns (sliding window, two pointers, etc). Combine patterns for hard problems.

    ---

    ## 2. Core Data Structures & Patterns

    ### Arrays & Strings
    - Master: Two pointers, sliding window, prefix/suffix, pattern matching, frequency counting.
    - Key: Optimize for O(1) space, O(n) time. Use hash maps for fast lookups.

    ### Linked Lists
    - Master: Singly/doubly/circular, insert/delete, reverse, detect cycles, merge lists.
    - Key: Use fast/slow pointers for cycle detection. In-place reversal is a must.

    ### Stacks & Queues
    - Master: Stack/queue implementation, monotonic stack, min stack, expression evaluation, BFS with queue.
    - Key: Use stack for backtracking, queue for level-order traversal.

    ### Hash Tables
    - Master: Hash map/set, collision handling, frequency counting, anagrams, two-sum.
    - Key: O(1) average for insert/search/delete. Use for deduplication and fast lookups.

    ### Trees
    - Master: Traversals (inorder, preorder, postorder, level), BST ops, LCA, diameter, serialization, AVL, segment/fenwick tree.
    - Key: Recursion for traversals, iterative for space efficiency. Know tree-to-DLL, Morris traversal.

    ### Heaps
    - Master: Min/max heap, heapify, top K, median finder, merge K lists, heapq in Python.
    - Key: Use heapq for min-heap, push negatives for max-heap. Use for priority queues, streaming medians.

    ### Tries
    - Master: Insert/search/prefix, autocomplete, delete, XOR trie, autocomplete system.
    - Key: Use for prefix search, word games, max XOR, search suggestions.

    ### Graphs
    - Master: BFS/DFS, cycle detection, topological sort, connected components, bipartite check, Dijkstra, Bellman-Ford, Floyd-Warshall, MST (Prim/Kruskal), Union-Find, Tarjan’s algorithm.
    - Key: Adjacency list for sparse, matrix for dense. Use Union-Find for cycle/MST. Know path compression.

    ### Bit Manipulation
    - Master: AND/OR/XOR/NOT, power of two, count set bits, single number, missing number, power set.
    - Key: Use XOR for unique elements, bit tricks for optimization.

    ### Dynamic Programming
    - Master: Memoization, tabulation, 1D/2D DP, knapsack, LCS, LIS, edit distance, coin change, house robber.
    - Key: Break into subproblems, cache results, build up from base cases.

    ### Backtracking & Greedy
    - Master: Subsets, permutations, combinations, N-Queens, Sudoku, word search, activity selection, interval problems, greedy coin change, Huffman coding.
    - Key: Use backtracking for exhaustive search, greedy for local optimal.

    ---

    ## 3. Execution: Interview Patterns & Templates

    - **Sliding Window**: Fixed/variable window, max/min subarray, substring problems.
    - **Two Pointers**: Opposite/same direction, fast/slow, palindrome, pair sum.
    - **Monotonic Stack/Queue**: Next greater/smaller, sliding window max, histogram area.
    - **BFS/DFS**: Level order, shortest path, connected components, multi-source BFS.
    - **Heap/Priority Queue**: Top K, median, merge lists, scheduling.
    - **Trie**: Prefix search, autocomplete, max XOR.
    - **Union-Find**: Connected components, cycle detection, MST.
    - **Bit Tricks**: Power of two, set bits, XOR for single number.
    - **DP**: 1D/2D, knapsack, LCS, LIS, edit distance, coin change.
    - **Backtracking**: Subsets, permutations, N-Queens, Sudoku.

    ---

    ## 4. Interview Defense: How to Stand Out

    - **State Complexity**: Always. Justify with code or table.
    - **Draw Diagrams**: Recursion trees, pointer movement, graph traversal.
    - **Explain Tradeoffs**: Time vs space, brute force vs optimized, recursion vs iteration.
    - **Edge Cases**: List and handle them. Null, empty, single, duplicates, sorted, unsorted.
    - **Testing**: Walk through with examples. Trace code for correctness.
    - **Optimize**: Start brute force, then improve. Show thought process.
    - **Communicate**: Think aloud, ask clarifying questions, explain choices.

    ---

    ## 5. Practice & Mastery Checklist

    - [ ] Arrays/Strings: ___/100
    - [ ] Linked Lists: ___/50
    - [ ] Trees: ___/50
    - [ ] Graphs: ___/50
    - [ ] DP: ___/50
    - [ ] Backtracking: ___/30
    - [ ] Greedy: ___/20
    - [ ] Bit Manipulation: ___/20
    - [ ] Heaps/Tries: ___/20
    - [ ] System Design: ___/10

    **Daily**: Review concepts, solve 2-3 problems, reflect on patterns.
    **Weekly**: Complete 1 major topic, review weak areas, participate in contests.
    **Monthly**: Master 3-4 topics, build projects, complete problem lists.

    ---

    ## 6. Capstone Projects & Real-World

    - **LRU Cache**: Doubly linked list + hash map.
    - **Graph Pathfinder**: BFS/DFS, Dijkstra.
    - **Tree Visualizer**: Traversals, recursion.
    - **Algorithm Visualizer**: Patterns, step-by-step.
    - **Competitive Programming**: Timed practice, code quality.
    - **GitHub Portfolio**: Clean, well-documented code.

    ---

    ## 7. Rapid Recall (Turbo Notes)
    - Arrays: Two pointers, sliding window, hash map.
    - Linked List: Fast/slow, reverse, merge.
    - Stack/Queue: Monotonic, min stack, BFS.
    - Tree: Traversals, BST, LCA, diameter.
    - Heap: Top K, median, merge lists.
    - Trie: Prefix, autocomplete, max XOR.
    - Graph: BFS/DFS, Dijkstra, MST, Union-Find.
    - Bit: XOR, set bits, power of two.
    - DP: Memo, tab, knapsack, LCS, LIS.
    - Backtrack: Subsets, perms, N-Queens.

    ---

    **Interview mantra:**
    1. Map problem to pattern.
    2. State complexity.
    3. Draw/trace for clarity.
    4. Defend tradeoffs.
    5. Communicate every step.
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