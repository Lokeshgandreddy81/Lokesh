This file has been deleted as it has been merged into notes.md.
# The Complete DSA Textbook: Mastery Through Pattern Recognition
## Part 1: Foundations

### Chapter 1: Time & Space Complexity Analysis

#### 1.1 Understanding Asymptotic Behavior

Time and space complexity are not about measuring absolute execution time or memory in bytes—they describe how your algorithm's performance scales as input size grows. This distinction is fundamental to computer science because:

- Your code runs on different machines with different speeds
- What matters is the growth rate, not the absolute numbers
- A good algorithm on a slow machine beats a bad algorithm on a fast machine at scale

**Definition:** Asymptotic complexity measures the limiting behavior of a function as the input size approaches infinity.

#### 1.2 Big O Notation: Upper Bound

Big O describes the worst-case or upper bound performance—the maximum resources an algorithm could consume.

Common complexities from fastest to slowest:

O(1) < O(log n) < O(√n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2^n) < O(n!)

Why each matters:

- **O(1)**: Constant time. Dictionary lookup, array indexing. No matter how big your input, time is constant.
- **O(log n)**: Logarithmic. Binary search, balanced tree operations. Halving input each step.
- **O(n)**: Linear. Single loop through all items. Time grows proportionally with input.
- **O(n log n)**: Linearithmic. Merge sort, quick sort (average). n iterations of log(n) operations.
- **O(n²)**: Quadratic. Nested loops. Bubble sort, insertion sort. Unscalable for large inputs.
- **O(2^n)**: Exponential. Recursion without memoization. Each step doubles work.
- **O(n!)**: Factorial. Generating all permutations. Practically unusable beyond n=10.

**Practical implications at scale:**

|  Algorithm | n=10 | n=100 | n=1,000 | n=1,000,000  |
| --- | --- | --- | --- | --- |
|  O(1) | 1 | 1 | 1 | 1  |
|  O(log n) | 3.3 | 6.6 | 10 | 20  |
|  O(n) | 10 | 100 | 1,000 | 1,000,000  |
|  O(n log n) | 33 | 660 | 10,000 | 20,000,000  |
|  O(n²) | 100 | 10,000 | 1,000,000 | 10¹²  |
|  O(2^n) | 1,024 | 10³⁰ | 10³⁰¹ | Impossible  |

**Key insight:** For n = 1,000,000:

- O(n) algorithms: 1 million operations ≈ 1ms
- O(n²) algorithms: 10¹² operations ≈ 1 hour
- O(2^n) algorithms: Literally impossible

#### 1.3 Analyzing Real Code

```python
# Example 1: O(n) - Single loop
def find_max(arr):
    max_val = arr[0]
    for num in arr:  # Iterates n times
        if num > max_val:
            max_val = num
    return max_val
```

Why **O(n)**? The loop executes exactly n times. No matter what happens inside, you always visit every element once.

```python
# Example 2: O(n²) - Nested loops
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):  # Outer: n times
        for j in range(n - i - 1):  # Inner: up to n times
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
```

Why **O(n²)**? Outer loop runs n times. For each outer iteration, inner loop runs approximately n times. Total: n × n = n².

```python
# Example 3: O(log n) - Binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:  # Loop runs ~log(n) times
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Half the search space
        else:
            right = mid - 1  # Half the search space
    return -1
```

Why **O(log n)**? Each iteration cuts the search space in half. After k iterations, search space = n/2^k. When search space = 1, we stop: n/2^k = 1 → k = log₂(n).

```python
# Example 4: O(1) amortized complexity
def append_to_dynamic_array(arr, value):
    if len(arr) == capacity(arr):
        resize(arr)  # Expensive: O(n)
    arr.append(value)  # Usually O(1)
```

Why **O(1) amortized**? Although resize happens occasionally (O(n)), it happens rarely. On average, each append costs O(1). This is why Python's list.append() is considered O(1).

#### 1.4 Space Complexity

Space complexity measures memory usage, not time.

```python
# O(1) space - Only constant extra memory
def reverse_string_in_place(s):
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]  # Only 2 pointers
        left += 1
        right -= 1

# O(n) space - Creates new array of size n
def reverse_string_copy(s):
    return s[::-1]  # Creates new string, O(n) space

# O(n) space - Recursion call stack
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)  # Call stack depth = n
```

#### 1.5 Dropping Constants and Lower Terms

Big O ignores constant factors because constants don't matter at scale.

- O(2n) = O(n) # Double speed doesn't change asymptotic behavior
- O(n + 10) = O(n) # Adding constant is insignificant for large n
- O(n² + n) = O(n²) # Quadratic dominates linear
- O(n² + 2n log n) = O(n²) # Highest power term dominates

**Example:**

- Algorithm A: 2n operations
- Algorithm B: n² operations

For n=10:
- A: 20 operations
- B: 100 operations (5x slower)

For n=1,000,000:
- A: 2,000,000 operations
- B: 10¹² operations (500 million times slower!)

The difference explodes as n grows. This is why O(2n) and O(n) are considered equivalent.

#### 1.6 Best, Average, and Worst Case

Most algorithms have different complexities under different conditions:

```python
# Quicksort: Average O(n log n), Worst O(n²)
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    # Best case: Pivot splits evenly → O(n log n)
    # Worst case: Pivot is always smallest/largest → O(n²)
    return quicksort(left) + middle + quicksort(right)
```

When analyzing complexity, assume worst case unless specified otherwise. This is because:

- You want to guarantee performance
- Average case is harder to prove
- Worst case tells you maximum resources needed

### Chapter 2: Recursion

#### 2.1 The Recursive Paradigm

Recursion solves a problem by breaking it into smaller instances of the same problem. Every recursive solution has two parts:

1. **Base Case**: The simplest instance that can be solved directly
2. **Recursive Case**: Break the problem into smaller subproblems

```python
def factorial(n):
    # Base case
    if n <= 1:
        return 1
    # Recursive case
    return n * factorial(n - 1)
```

#### 2.2 Understanding the Call Stack

When a function calls itself, each call is stored on the call stack:

```
factorial(4)
  → factorial(3)
      → factorial(2)
          → factorial(1)
              → return 1
          → return 2 * 1 = 2
      → return 3 * 2 = 6
  → return 4 * 6 = 24
```

The call stack can overflow if recursion goes too deep (typically ~1000-5000 calls depending on language).

#### 2.3 Tail Recursion vs Regular Recursion

**Regular Recursion:**
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)  # Multiplication happens after recursive call
```

**Tail Recursion:**
```python
def factorial_tail(n, acc=1):
    if n <= 1:
        return acc
    return factorial_tail(n - 1, n * acc)  # Recursive call is last operation
```

Tail recursion can be optimized by compilers to use constant stack space (though Python doesn't do this optimization).

### Chapter 3: Graph Algorithms

#### 10.1 Graph Representation

```python
# Adjacency List (recommended for sparse graphs)
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}

# Adjacency Matrix (for dense graphs)
adj_matrix = [
    [0, 1, 1, 0],  # A connects to B, C
    [1, 0, 0, 1],  # B connects to A, D
    [1, 0, 0, 1],  # C connects to A, D
    [0, 1, 1, 0]   # D connects to B, C
]
```

#### 10.2 BFS: Shortest Path in Unweighted Graph

```python
from collections import deque

def bfs_shortest_path(graph, start, end):
    """Find shortest path from start to end using BFS"""
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        node, path = queue.popleft()

        if node == end:
            return path

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}

print(bfs_shortest_path(graph, 'A', 'D'))  # Output: ['A', 'B', 'D']
```

#### 10.3 DFS: Detecting Cycles

```python
def has_cycle(graph):
    """Detect cycle in directed graph using DFS"""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}

    def dfs(node):
        if color[node] == GRAY:  # Back edge found
            return True
        if color[node] == BLACK:  # Already processed
            return False
        color[node] = GRAY

        for neighbor in graph.get(node, []):
            if dfs(neighbor):
                return True
        color[node] = BLACK
        return False

    for node in graph:
        if color[node] == WHITE:
            if dfs(node):
                return True
    return False

# Cycle detection example
graph_with_cycle = {
    'A': ['B'],
    'B': ['C'],
    'C': ['A']  # Creates cycle A → B → C → A
}

print(has_cycle(graph_with_cycle))  # Output: True
```

#### 10.4 Dijkstra's Algorithm: Shortest Path with Weights

```python
import heapq

def dijkstra(graph, start):
    """
    Find shortest path from start to all nodes using Dijkstra.
    graph: {node: [(neighbor, weight), ...]}
    """
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]  # (distance, node)

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        if current_dist > distances[current_node]:
            continue

        for neighbor, weight in graph.get(current_node, []):
            new_dist = current_dist + weight

            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return distances

# Example
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8)],
    'D': [('B', 5), ('C', 8)]
}

print(dijkstra(graph, 'A'))
# Output: {'A': 0, 'C': 2, 'B': 3, 'D': 8}
```

### Chapter 11: Bit Manipulation

#### 11.1 Fundamental Bit Operations

```python
# AND (&): Both bits must be 1
5 & 3  # 0101 & 0011 = 0001 = 1

# OR (|): At least one bit is 1
5 | 3  # 0101 | 0011 = 0111 = 7

# XOR (^): Bits are different
5 ^ 3  # 0101 ^ 0011 = 0110 = 6

# NOT (~): Flip all bits
~5  # Flips bits (implementation-dependent)

# Left shift (<<): Multiply by 2^k
5 << 1  # 0101 << 1 = 1010 = 10 (5 * 2 = 10)

# Right shift (>>): Divide by 2^k
5 >> 1  # 0101 >> 1 = 0010 = 2 (5 // 2 = 2)
```

#### 11.2 Pattern 1: Check if Power of Two

```python
def is_power_of_two(n):
    """Check if n is power of 2 using bit trick"""
    if n <= 0:
        return False

    # Powers of 2 have exactly one bit set
    # n & (n-1) removes the rightmost set bit
    # If n is power of 2, result is 0
    return n & (n - 1) == 0

print(is_power_of_two(8))  # True (1000)
print(is_power_of_two(6))  # False (0110)
```

**Why it works:**
- 8 = 1000₂, 7 = 0111₂, 8 & 7 = 0000₂ ✓
- 6 = 0110₂, 5 = 0101₂, 6 & 5 = 0100₂ ✗

#### 11.3 Pattern 2: XOR Trick - Single Number

```python
def single_number(nums):
    """
    Find number appearing once when all others appear twice.
    XOR cancels out duplicates.
    """
    result = 0
    for num in nums:
        result ^= num
    return result

print(single_number([4, 1, 2, 1, 2]))  # Output: 4
# Trace: 0 ^ 4 ^ 1 ^ 2 ^ 1 ^ 2
#     = 4 ^ (1 ^ 1) ^ (2 ^ 2)
#     = 4 ^ 0 ^ 0 = 4
```

**Why it works:**
- a ^ a = 0 (same number XORed cancels)
- a ^ 0 = a (any number XORed with 0 is itself)
- XOR is commutative and associative

#### 11.4 Pattern 3: Count Set Bits

```python
def count_set_bits(n):
    """Count number of 1s in binary representation"""
    count = 0
    while n:
        count += n & 1  # Check if last bit is 1
        n >>= 1  # Right shift by 1
    return count

print(count_set_bits(5))  # Output: 2 (0101 has two 1s)
```

**Optimized using Brian Kernighan's Algorithm:**

```python
def count_set_bits_optimized(n):
    """Faster: only iterate through set bits"""
    count = 0
    while n:
        n &= n - 1  # Remove rightmost set bit
        count += 1
    return count

print(count_set_bits_optimized(5))  # Output: 2
```

## Conclusion: Mastering DSA

To become proficient in data structures and algorithms:

1. **Understand the foundations**: Complexity analysis, recursion, basic iteration
2. **Internalize patterns**: Sliding window, two pointers, hash maps aren't random—they solve specific problem classes
3. **Build intuition through implementation**: Code everything, don't just read
4. **Practice cross-pattern recognition**: Learn to spot when multiple patterns combine
5. **Optimize systematically**: Start with correct solution, then optimize complexity

The patterns and techniques in this textbook form the backbone of technical interviews at top companies. Master them at a conceptual level, and you'll recognize and solve problems instinctively.

---

*End of DSA Textbook*
