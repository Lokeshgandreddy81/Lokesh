# CHAPTER 7: TREE ALGORITHMS MASTERY

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Tree Core Concepts
- The 8 Essential Patterns
- Traversal Methods
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Tree Traversals
- Pattern 2: BST Operations
- Pattern 3: Path Problems
- Pattern 4: LCA (Lowest Common Ancestor)
- Pattern 5: Tree Construction
- Pattern 6: Tree Validation
- Pattern 7: Level Order Problems
- Pattern 8: Tree to Linked List

## PART 3: LEETCODE PROBLEMS MAPPED
- Easy (15 problems)
- Medium (25 problems)
- Hard (10 problems)

---

# INTRODUCTION: MASTERING TREES

Trees are hierarchical data structures:
- Binary Trees, BST, AVL
- Tree traversals are fundamental
- Recursive thinking essential
- Foundation for advanced algorithms

**Why master this?**

1. Foundation for many algorithms
2. Interview favorite
3. Tests recursive thinking
4. Real-world applications

---

# CHAPTER 1: TREE TRAVERSALS

## Inorder Traversal

```python
def inorderTraversal(root):
    """
    Left -> Root -> Right
    """
    result = []
    
    def inorder(node):
        if node:
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
    
    inorder(root)
    return result
```

## Preorder Traversal

```python
def preorderTraversal(root):
    """
    Root -> Left -> Right
    """
    result = []
    
    def preorder(node):
        if node:
            result.append(node.val)
            preorder(node.left)
            preorder(node.right)
    
    preorder(root)
    return result
```

## Postorder Traversal

```python
def postorderTraversal(root):
    """
    Left -> Right -> Root
    """
    result = []
    
    def postorder(node):
        if node:
            postorder(node.left)
            postorder(node.right)
            result.append(node.val)
    
    postorder(root)
    return result
```

## Level Order Traversal

**LeetCode 102 (Medium)**

```python
def levelOrder(root):
    """
    BFS level by level.
    """
    from collections import deque
    
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level_size = len(queue)
        level = []
        
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result
```

---

# CHAPTER 2: BST OPERATIONS

## Validate Binary Search Tree

**LeetCode 98 (Medium)**

```python
def isValidBST(root):
    """
    Validate if tree is valid BST.
    """
    def validate(node, min_val, max_val):
        if not node:
            return True
        
        if node.val <= min_val or node.val >= max_val:
            return False
        
        return (validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val))
    
    return validate(root, float('-inf'), float('inf'))
```

## Search in BST

**LeetCode 700 (Easy)**

```python
def searchBST(root, val):
    """
    Search for value in BST.
    """
    while root and root.val != val:
        root = root.left if val < root.val else root.right
    return root
```

## Insert into BST

**LeetCode 701 (Medium)**

```python
def insertIntoBST(root, val):
    """
    Insert value into BST.
    """
    if not root:
        return TreeNode(val)
    
    if val < root.val:
        root.left = insertIntoBST(root.left, val)
    else:
        root.right = insertIntoBST(root.right, val)
    
    return root
```

---

# CHAPTER 3: PATH PROBLEMS

## Maximum Path Sum

**LeetCode 124 (Hard)**

```python
def maxPathSum(root):
    """
    Find maximum path sum in binary tree.
    """
    max_sum = float('-inf')
    
    def max_gain(node):
        nonlocal max_sum
        
        if not node:
            return 0
        
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)
        
        current_path = node.val + left_gain + right_gain
        max_sum = max(max_sum, current_path)
        
        return node.val + max(left_gain, right_gain)
    
    max_gain(root)
    return max_sum
```

## Binary Tree Maximum Path Sum

**LeetCode 543 (Easy) - Diameter**

```python
def diameterOfBinaryTree(root):
    """
    Find diameter (longest path between nodes).
    """
    max_diameter = 0
    
    def height(node):
        nonlocal max_diameter
        
        if not node:
            return 0
        
        left_height = height(node.left)
        right_height = height(node.right)
        
        max_diameter = max(max_diameter, left_height + right_height)
        
        return 1 + max(left_height, right_height)
    
    height(root)
    return max_diameter
```

---

# CHAPTER 4: LCA (LOWEST COMMON ANCESTOR)

## Lowest Common Ancestor of BST

**LeetCode 235 (Easy)**

```python
def lowestCommonAncestor(root, p, q):
    """
    Find LCA in BST.
    """
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root
```

## Lowest Common Ancestor of Binary Tree

**LeetCode 236 (Medium)**

```python
def lowestCommonAncestor(root, p, q):
    """
    Find LCA in binary tree.
    """
    if not root or root == p or root == q:
        return root
    
    left = lowestCommonAncestor(root.left, p, q)
    right = lowestCommonAncestor(root.right, p, q)
    
    if left and right:
        return root
    
    return left or right
```

---

# CHAPTER 5: TREE CONSTRUCTION

## Construct Binary Tree from Preorder and Inorder

**LeetCode 105 (Medium)**

```python
def buildTree(preorder, inorder):
    """
    Build tree from preorder and inorder traversal.
    """
    if not preorder or not inorder:
        return None
    
    root_val = preorder[0]
    root = TreeNode(root_val)
    
    root_index = inorder.index(root_val)
    
    root.left = buildTree(preorder[1:1+root_index], inorder[:root_index])
    root.right = buildTree(preorder[1+root_index:], inorder[root_index+1:])
    
    return root
```

## Serialize and Deserialize Binary Tree

**LeetCode 297 (Hard)**

```python
def serialize(root):
    """
    Serialize tree to string.
    """
    def dfs(node):
        if not node:
            return ['None']
        return [str(node.val)] + dfs(node.left) + dfs(node.right)
    
    return ','.join(dfs(root))

def deserialize(data):
    """
    Deserialize string to tree.
    """
    values = iter(data.split(','))
    
    def dfs():
        val = next(values)
        if val == 'None':
            return None
        node = TreeNode(int(val))
        node.left = dfs()
        node.right = dfs()
        return node
    
    return dfs()
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (15 Problems)

1. 94 - Binary Tree Inorder Traversal **
2. 100 - Same Tree **
3. 101 - Symmetric Tree **
4. 104 - Maximum Depth of Binary Tree **
5. 108 - Convert Sorted Array to BST **
6. 110 - Balanced Binary Tree **
7. 111 - Minimum Depth of Binary Tree **
8. 112 - Path Sum **
9. 226 - Invert Binary Tree **
10. 235 - Lowest Common Ancestor of BST **
11. 257 - Binary Tree Paths **
12. 404 - Sum of Left Leaves **
13. 543 - Diameter of Binary Tree **
14. 617 - Merge Two Binary Trees **
15. 700 - Search in BST **

## Medium (25 Problems)

1. 102 - Binary Tree Level Order Traversal **
2. 105 - Construct Binary Tree from Preorder and Inorder **
3. 106 - Construct Binary Tree from Inorder and Postorder **
4. 98 - Validate Binary Search Tree **
5. 199 - Binary Tree Right Side View **
6. 236 - Lowest Common Ancestor **
7. 230 - Kth Smallest Element in BST **
8. 285 - Inorder Successor in BST **
9. 314 - Binary Tree Vertical Order Traversal **
10. 337 - House Robber III **
11. 450 - Delete Node in BST **
12. 501 - Find Mode in BST **
13. 513 - Find Bottom Left Tree Value **
14. 515 - Find Largest Value in Each Row **
15. 538 - Convert BST to Greater Tree **
16. 654 - Maximum Binary Tree **
17. 662 - Maximum Width of Binary Tree **
18. 701 - Insert into BST **
19. 863 - All Nodes Distance K in Binary Tree **
20. 889 - Construct Binary Tree from Preorder and Postorder **
21. 894 - All Possible Full Binary Trees **
22. 958 - Check Completeness of Binary Tree **
23. 979 - Distribute Coins in Binary Tree **
24. 987 - Vertical Order Traversal **
25. 1026 - Maximum Difference Between Node and Ancestor **

## Hard (10 Problems)

1. 124 - Binary Tree Maximum Path Sum **
2. 297 - Serialize and Deserialize Binary Tree **
3. 428 - Serialize and Deserialize N-ary Tree **
4. 968 - Binary Tree Cameras **
5. 987 - Vertical Order Traversal **
6. 1028 - Recover a Tree From Preorder Traversal **
7. 1457 - Pseudo-Palindromic Paths **
8. 1522 - Diameter of N-Ary Tree **
9. 1602 - Find Nearest Right Node in Binary Tree **
10. 1644 - Lowest Common Ancestor II **

---

# TREE TEMPLATES

## Template 1: DFS Traversal

```python
def dfs_traversal(root):
    if not root:
        return
    
    # Preorder: process root here
    dfs_traversal(root.left)
    # Inorder: process root here
    dfs_traversal(root.right)
    # Postorder: process root here
```

## Template 2: BFS Level Order

```python
from collections import deque

def bfs_level_order(root):
    if not root:
        return []
    
    queue = deque([root])
    result = []
    
    while queue:
        level_size = len(queue)
        level = []
        
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result
```

---

# COMMON PITFALLS & SOLUTIONS

## Pitfall 1: Not Handling None

```python
# WRONG
if root.val == target:

# CORRECT
if root and root.val == target:
```

## Pitfall 2: Mutating Tree During Traversal

```python
# WRONG - May cause issues
def traverse(node):
    node.val = new_val
    traverse(node.left)
    traverse(node.right)

# CORRECT - Be careful with mutations
```

---

# FINAL MASTERY CHECKLIST

- [ ] Can perform all traversals
- [ ] Can validate BST
- [ ] Can find LCA
- [ ] Can construct trees
- [ ] Can solve path problems
- [ ] Can handle edge cases
- [ ] Can solve all mapped problems
- [ ] Can teach trees to others

---

# END OF TREE ALGORITHMS MASTERY

**Total: 50+ Problems | 8 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a TREE ALGORITHMS MASTER.**
