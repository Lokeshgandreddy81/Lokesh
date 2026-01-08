# CHAPTER 9: BACKTRACKING STRATEGIES MASTERY

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Backtracking Core Concepts
- The 6 Essential Patterns
- Template & Framework
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Subsets & Combinations
- Pattern 2: Permutations
- Pattern 3: Constraint Satisfaction
- Pattern 4: Path Finding
- Pattern 5: Partitioning
- Pattern 6: Advanced Backtracking

## PART 3: LEETCODE PROBLEMS MAPPED
- Easy (5 problems)
- Medium (25 problems)
- Hard (10 problems)

---

# INTRODUCTION: MASTERING BACKTRACKING

Backtracking explores all possibilities:
- Systematic search
- Prune invalid paths
- Recurse and backtrack
- Foundation for many algorithms

**Why master this?**

1. Appears in 15%+ of problems
2. Interview favorite
3. Tests recursive thinking
4. Essential for constraint problems

---

# CHAPTER 1: BACKTRACKING TEMPLATE

## Generic Template

```python
def backtrack(candidate, ...):
    if is_solution(candidate):
        output(candidate)
        return
    
    for next_candidate in generate_candidates():
        if is_valid(next_candidate):
            make_move(next_candidate)
            backtrack(next_candidate, ...)
            unmake_move(next_candidate)  # Backtrack
```

---

# CHAPTER 2: SUBSETS & COMBINATIONS

## Subsets

**LeetCode 78 (Medium)**

```python
def subsets(nums):
    """
    Generate all subsets.
    """
    result = []
    
    def backtrack(start, path):
        result.append(path[:])
        
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return result
```

## Combinations

**LeetCode 77 (Medium)**

```python
def combine(n, k):
    """
    Generate all combinations of k numbers from 1..n.
    """
    result = []
    
    def backtrack(start, path):
        if len(path) == k:
            result.append(path[:])
            return
        
        for i in range(start, n + 1):
            path.append(i)
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(1, [])
    return result
```

## Combination Sum

**LeetCode 39 (Medium)**

```python
def combinationSum(candidates, target):
    """
    Find all unique combinations that sum to target.
    """
    result = []
    
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                continue
            
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])
            path.pop()
    
    backtrack(0, [], target)
    return result
```

---

# CHAPTER 3: PERMUTATIONS

## Permutations

**LeetCode 46 (Medium)**

```python
def permute(nums):
    """
    Generate all permutations.
    """
    result = []
    
    def backtrack(path):
        if len(path) == len(nums):
            result.append(path[:])
            return
        
        for num in nums:
            if num in path:
                continue
            path.append(num)
            backtrack(path)
            path.pop()
    
    backtrack([])
    return result
```

## Permutations II (With Duplicates)

**LeetCode 47 (Medium)**

```python
def permuteUnique(nums):
    """
    Generate all unique permutations.
    """
    nums.sort()
    result = []
    used = [False] * len(nums)
    
    def backtrack(path):
        if len(path) == len(nums):
            result.append(path[:])
            return
        
        for i in range(len(nums)):
            if used[i] or (i > 0 and nums[i] == nums[i-1] and not used[i-1]):
                continue
            
            used[i] = True
            path.append(nums[i])
            backtrack(path)
            path.pop()
            used[i] = False
    
    backtrack([])
    return result
```

---

# CHAPTER 4: CONSTRAINT SATISFACTION

## N-Queens

**LeetCode 51 (Hard)**

```python
def solveNQueens(n):
    """
    Place n queens on n×n board.
    """
    result = []
    board = ['.' * n for _ in range(n)]
    
    def is_safe(row, col):
        # Check column
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        
        # Check diagonals
        for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
            if board[i][j] == 'Q':
                return False
        
        for i, j in zip(range(row-1, -1, -1), range(col+1, n)):
            if board[i][j] == 'Q':
                return False
        
        return True
    
    def backtrack(row):
        if row == n:
            result.append(board[:])
            return
        
        for col in range(n):
            if is_safe(row, col):
                board[row] = board[row][:col] + 'Q' + board[row][col+1:]
                backtrack(row + 1)
                board[row] = board[row][:col] + '.' + board[row][col+1:]
    
    backtrack(0)
    return result
```

## Sudoku Solver

**LeetCode 37 (Hard)**

```python
def solveSudoku(board):
    """
    Solve 9×9 sudoku puzzle.
    """
    def is_valid(row, col, num):
        # Check row
        for j in range(9):
            if board[row][j] == num:
                return False
        
        # Check column
        for i in range(9):
            if board[i][col] == num:
                return False
        
        # Check box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if board[i][j] == num:
                    return False
        
        return True
    
    def backtrack():
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    for num in '123456789':
                        if is_valid(i, j, num):
                            board[i][j] = num
                            if backtrack():
                                return True
                            board[i][j] = '.'
                    return False
        return True
    
    backtrack()
```

---

# CHAPTER 5: WORD SEARCH

## Word Search

**LeetCode 79 (Medium)**

```python
def exist(board, word):
    """
    Search word in 2D board.
    """
    m, n = len(board), len(board[0])
    
    def backtrack(row, col, index):
        if index == len(word):
            return True
        
        if (row < 0 or row >= m or col < 0 or col >= n or
            board[row][col] != word[index]):
            return False
        
        temp = board[row][col]
        board[row][col] = '#'  # Mark visited
        
        found = (backtrack(row+1, col, index+1) or
                 backtrack(row-1, col, index+1) or
                 backtrack(row, col+1, index+1) or
                 backtrack(row, col-1, index+1))
        
        board[row][col] = temp  # Restore
        return found
    
    for i in range(m):
        for j in range(n):
            if backtrack(i, j, 0):
                return True
    
    return False
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (5 Problems)

1. 78 - Subsets **
2. 17 - Letter Combinations of Phone Number **
3. 46 - Permutations **
4. 77 - Combinations **
5. 784 - Letter Case Permutation **

## Medium (25 Problems)

1. 39 - Combination Sum **
2. 40 - Combination Sum II **
3. 47 - Permutations II **
4. 51 - N-Queens **
5. 52 - N-Queens II **
6. 79 - Word Search **
7. 90 - Subsets II **
8. 93 - Restore IP Addresses **
9. 131 - Palindrome Partitioning **
10. 216 - Combination Sum III **
11. 254 - Factor Combinations **
12. 291 - Word Pattern II **
13. 294 - Flip Game II **
14. 306 - Additive Number **
15. 320 - Generalized Abbreviation **
16. 351 - Android Unlock Patterns **
17. 357 - Count Numbers with Unique Digits **
18. 401 - Binary Watch **
19. 526 - Beautiful Arrangement **
20. 784 - Letter Case Permutation **
21. 797 - All Paths From Source to Target **
22. 842 - Split Array into Fibonacci Sequence **
23. 1079 - Letter Tile Possibilities **
24. 1239 - Maximum Length of a Concatenated String **
25. 1593 - Split a String Into the Max Number **

## Hard (10 Problems)

1. 37 - Sudoku Solver **
2. 51 - N-Queens **
3. 212 - Word Search II **
4. 282 - Expression Add Operators **
5. 425 - Word Squares **
6. 489 - Robot Room Cleaner **
7. 679 - 24 Game **
8. 691 - Stickers to Spell Word **
9. 753 - Cracking the Safe **
10. 980 - Unique Paths III **

---

# FINAL MASTERY CHECKLIST

- [ ] Can implement backtracking template
- [ ] Can generate subsets/combinations
- [ ] Can generate permutations
- [ ] Can solve constraint problems
- [ ] Can handle duplicates
- [ ] Can optimize with pruning
- [ ] Can solve all mapped problems
- [ ] Can teach backtracking to others

---

# END OF BACKTRACKING STRATEGIES MASTERY

**Total: 40+ Problems | 6 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a BACKTRACKING MASTER.**
