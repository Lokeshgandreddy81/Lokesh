# STACK PATTERNS EXPERT MASTERCLASS

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Stack Core Concepts
- The 6 Essential Patterns
- Monotonic Stack
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Valid Parentheses
- Pattern 2: Next Greater/Smaller Element
- Pattern 3: Monotonic Stack
- Pattern 4: Expression Evaluation
- Pattern 5: Stack with Min/Max
- Pattern 6: Nested Structure Processing

## PART 3: ADVANCED TECHNIQUES
- Monotonic Stack Variations
- Two-Pass Algorithms
- Stack Simulation

## PART 4: LEETCODE PROBLEMS MAPPED
- Easy (10 problems)
- Medium (20 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING STACKS

Stack is a LIFO (Last In First Out) data structure:
- Perfect for tracking order
- Great for parentheses/bracket matching
- Monotonic stack for next greater/smaller
- Expression evaluation

**Why master this?**

1. Appears in 10%+ of problems
2. Foundation for recursion simulation
3. Interview favorite
4. Elegant solutions

---

# CHAPTER 1: VALID PARENTHESES

## Valid Parentheses

**LeetCode 20 (Easy) - CLASSIC**

```python
def isValid(s):
    """
    Check if parentheses are valid.
    """
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            top = stack.pop() if stack else '#'
            if mapping[char] != top:
                return False
        else:
            stack.append(char)
    
    return not stack
```

## Remove Invalid Parentheses

**LeetCode 301 (Hard)**

```python
def removeInvalidParentheses(s):
    """
    Remove minimum number of invalid parentheses.
    """
    def is_valid(s):
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0
    
    def dfs(s, start, left_rem, right_rem):
        if left_rem == 0 and right_rem == 0:
            if is_valid(s):
                result.add(s)
            return
        
        for i in range(start, len(s)):
            if i > start and s[i] == s[i-1]:
                continue
            if s[i] == '(' and left_rem > 0:
                dfs(s[:i] + s[i+1:], i, left_rem - 1, right_rem)
            if s[i] == ')' and right_rem > 0:
                dfs(s[:i] + s[i+1:], i, left_rem, right_rem - 1)
    
    left, right = 0, 0
    for char in s:
        if char == '(':
            left += 1
        elif char == ')':
            if left == 0:
                right += 1
            else:
                left -= 1
    
    result = set()
    dfs(s, 0, left, right)
    return list(result)
```

---

# CHAPTER 2: NEXT GREATER/SMALLER ELEMENT

## Next Greater Element I

**LeetCode 496 (Easy)**

```python
def nextGreaterElement(nums1, nums2):
    """
    Find next greater element for each element in nums1.
    """
    stack = []
    next_greater = {}
    
    for num in nums2:
        while stack and stack[-1] < num:
            next_greater[stack.pop()] = num
        stack.append(num)
    
    return [next_greater.get(num, -1) for num in nums1]
```

## Next Greater Element II (Circular)

**LeetCode 503 (Medium)**

```python
def nextGreaterElements(nums):
    """
    Find next greater element in circular array.
    """
    n = len(nums)
    result = [-1] * n
    stack = []
    
    # Traverse twice for circular array
    for i in range(2 * n):
        num = nums[i % n]
        while stack and nums[stack[-1]] < num:
            result[stack.pop()] = num
        if i < n:
            stack.append(i)
    
    return result
```

## Daily Temperatures

**LeetCode 739 (Medium)**

```python
def dailyTemperatures(temperatures):
    """
    Find number of days until warmer temperature.
    """
    result = [0] * len(temperatures)
    stack = []  # Store indices
    
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev_index = stack.pop()
            result[prev_index] = i - prev_index
        stack.append(i)
    
    return result
```

---

# CHAPTER 3: MONOTONIC STACK

## Largest Rectangle in Histogram

**LeetCode 84 (Hard)**

```python
def largestRectangleArea(heights):
    """
    Find largest rectangle area in histogram.
    Use monotonic increasing stack.
    """
    stack = []
    max_area = 0
    heights.append(0)  # Sentinel
    
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    
    return max_area
```

## Trapping Rain Water

**LeetCode 42 (Hard)**

```python
def trap(height):
    """
    Compute trapped rainwater using stack.
    """
    stack = []
    water = 0
    
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()
            if not stack:
                break
            width = i - stack[-1] - 1
            bounded_height = min(h, height[stack[-1]]) - height[bottom]
            water += width * bounded_height
        stack.append(i)
    
    return water
```

---

# CHAPTER 4: EXPRESSION EVALUATION

## Basic Calculator

**LeetCode 224 (Hard)**

```python
def calculate(s):
    """
    Evaluate expression with +, -, parentheses.
    """
    stack = []
    num = 0
    sign = 1
    result = 0
    
    for char in s:
        if char.isdigit():
            num = num * 10 + int(char)
        elif char == '+':
            result += sign * num
            num = 0
            sign = 1
        elif char == '-':
            result += sign * num
            num = 0
            sign = -1
        elif char == '(':
            stack.append(result)
            stack.append(sign)
            result = 0
            sign = 1
        elif char == ')':
            result += sign * num
            num = 0
            result *= stack.pop()  # sign
            result += stack.pop()  # previous result
    
    return result + sign * num
```

## Evaluate Reverse Polish Notation

**LeetCode 150 (Medium)**

```python
def evalRPN(tokens):
    """
    Evaluate reverse Polish notation.
    """
    stack = []
    
    for token in tokens:
        if token in ['+', '-', '*', '/']:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    
    return stack[0]
```

---

# CHAPTER 5: STACK WITH MIN/MAX

## Min Stack

**LeetCode 155 (Easy)**

```python
class MinStack:
    """
    Stack that supports push, pop, top, and getMin in O(1).
    """
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self):
        if self.stack:
            val = self.stack.pop()
            if val == self.min_stack[-1]:
                self.min_stack.pop()
    
    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (10 Problems)

1. 20 - Valid Parentheses ***
2. 155 - Min Stack **
3. 225 - Implement Stack using Queues **
4. 232 - Implement Queue using Stacks **
5. 496 - Next Greater Element I **
6. 682 - Baseball Game **
7. 844 - Backspace String Compare **
8. 921 - Minimum Add to Make Parentheses Valid **
9. 1021 - Remove Outermost Parentheses **
10. 1047 - Remove All Adjacent Duplicates In String **

## Medium (20 Problems)

1. 150 - Evaluate Reverse Polish Notation **
2. 316 - Remove Duplicate Letters **
3. 394 - Decode String **
4. 496 - Next Greater Element I **
5. 503 - Next Greater Element II **
6. 636 - Exclusive Time of Functions **
7. 678 - Valid Parenthesis String **
8. 726 - Number of Atoms **
9. 739 - Daily Temperatures **
10. 768 - Max Chunks To Make Sorted II **
11. 856 - Score of Parentheses **
12. 895 - Maximum Frequency Stack **
13. 907 - Sum of Subarray Minimums **
14. 946 - Validate Stack Sequences **
15. 1019 - Next Greater Node In Linked List **
16. 1124 - Longest Well-Performing Interval **
17. 1130 - Minimum Cost Tree From Leaf Values **
18. 1190 - Reverse Substrings Between Each Pair of Parentheses **
19. 1381 - Design a Stack With Increment Operation **
20. 1438 - Longest Continuous Subarray With Absolute Diff **

## Hard (5 Problems)

1. 32 - Longest Valid Parentheses **
2. 42 - Trapping Rain Water **
3. 84 - Largest Rectangle in Histogram **
4. 224 - Basic Calculator **
5. 301 - Remove Invalid Parentheses **

---

# STACK TEMPLATES

## Template 1: Monotonic Stack

```python
def monotonic_stack(nums):
    stack = []
    result = [-1] * len(nums)
    
    for i, num in enumerate(nums):
        while stack and condition(nums[stack[-1]], num):
            index = stack.pop()
            result[index] = num  # or process
        stack.append(i)
    
    return result
```

## Template 2: Expression Evaluation

```python
def evaluate_expression(s):
    stack = []
    num = 0
    sign = 1
    
    for char in s:
        if char.isdigit():
            num = num * 10 + int(char)
        elif char == '+':
            # Process previous number
            stack.append(sign * num)
            num = 0
            sign = 1
        elif char == '-':
            stack.append(sign * num)
            num = 0
            sign = -1
        elif char == '(':
            stack.append(sign)
            stack.append('(')
            sign = 1
        elif char == ')':
            # Process until '('
            # ...
    
    return sum(stack) + sign * num
```

---

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Not Handling Empty Stack

```python
# WRONG
top = stack.pop()

# CORRECT
top = stack.pop() if stack else None
# Or
if stack:
    top = stack.pop()
```

## Pitfall 2: Wrong Stack Order

```python
# WRONG - For next greater, need decreasing stack
while stack and stack[-1] > num:  # Wrong condition

# CORRECT
while stack and stack[-1] < num:  # Decreasing stack
```

---

# FINAL MASTERY CHECKLIST

- [ ] Can identify stack problems
- [ ] Can code valid parentheses
- [ ] Can use monotonic stack
- [ ] Can evaluate expressions
- [ ] Can implement min/max stack
- [ ] Can handle nested structures
- [ ] Can avoid stack errors
- [ ] Can optimize stack operations
- [ ] Can solve all mapped problems
- [ ] Can teach stacks to others

---

# END OF STACK PATTERNS EXPERT MASTERCLASS

**Total: 35+ Problems | 6 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a STACK PATTERNS EXPERT.**
