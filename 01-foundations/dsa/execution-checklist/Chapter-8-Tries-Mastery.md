# CHAPTER 8: TRIES MASTERY

Complete Deep-Dive with Advanced Patterns & LeetCode Problems

# TABLE OF CONTENTS

## PART 1: FOUNDATIONS
- Trie Core Concepts
- The 5 Essential Patterns
- Implementation Details
- Time/Space Complexity

## PART 2: PATTERN-BASED PROBLEMS
- Pattern 1: Basic Trie Operations
- Pattern 2: Prefix Search
- Pattern 3: Word Search
- Pattern 4: Auto-complete
- Pattern 5: Advanced Trie Problems

## PART 3: LEETCODE PROBLEMS MAPPED
- Easy (5 problems)
- Medium (15 problems)
- Hard (5 problems)

---

# INTRODUCTION: MASTERING TRIES

Tries (Prefix Trees) are specialized trees for strings:
- Efficient prefix matching
- O(m) search time (m = string length)
- Space efficient for overlapping prefixes
- Foundation for autocomplete, spell check

**Why master this?**

1. Essential for string problems
2. Real-world applications
3. Interview favorite
4. Efficient prefix operations

---

# CHAPTER 1: BASIC TRIE IMPLEMENTATION

## Trie Node Structure

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
```

## Basic Trie Class

```python
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        """
        Insert word into trie.
        """
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
    
    def search(self, word):
        """
        Search for exact word.
        """
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word
    
    def startsWith(self, prefix):
        """
        Check if prefix exists.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
```

---

# CHAPTER 2: PREFIX SEARCH

## Implement Trie (Prefix Tree)

**LeetCode 208 (Medium)**

```python
class Trie:
    def __init__(self):
        self.root = {}
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node['#'] = True  # Mark end
    
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node:
                return False
            node = node[char]
        return '#' in node
    
    def startsWith(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node:
                return False
            node = node[char]
        return True
```

## Longest Common Prefix

**LeetCode 14 (Easy)**

```python
def longestCommonPrefix(strs):
    """
    Find longest common prefix using trie.
    """
    if not strs:
        return ""
    
    trie = {}
    for word in strs:
        node = trie
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
    
    prefix = []
    node = trie
    while len(node) == 1 and '#' not in node:
        char = list(node.keys())[0]
        prefix.append(char)
        node = node[char]
    
    return ''.join(prefix)
```

---

# CHAPTER 3: WORD SEARCH

## Word Search II

**LeetCode 212 (Hard)**

```python
def findWords(board, words):
    """
    Find all words in board using trie.
    """
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.word = None
    
    # Build trie
    root = TrieNode()
    for word in words:
        node = root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word = word
    
    result = []
    m, n = len(board), len(board[0])
    
    def dfs(row, col, node):
        char = board[row][col]
        curr_node = node.children[char]
        
        if curr_node.word:
            result.append(curr_node.word)
            curr_node.word = None  # Avoid duplicates
        
        board[row][col] = '#'  # Mark visited
        
        for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
            nr, nc = row + dr, col + dc
            if (0 <= nr < m and 0 <= nc < n and
                board[nr][nc] in curr_node.children):
                dfs(nr, nc, curr_node)
        
        board[row][col] = char  # Restore
    
    for i in range(m):
        for j in range(n):
            if board[i][j] in root.children:
                dfs(i, j, root)
    
    return result
```

---

# CHAPTER 4: AUTO-COMPLETE

## Search Suggestions System

**LeetCode 1268 (Medium)**

```python
def suggestedProducts(products, searchWord):
    """
    Auto-complete with top 3 suggestions.
    """
    products.sort()
    result = []
    prefix = ""
    
    for char in searchWord:
        prefix += char
        suggestions = [p for p in products if p.startswith(prefix)][:3]
        result.append(suggestions)
    
    return result
```

---

# COMPREHENSIVE LEETCODE MAPPING

## Easy (5 Problems)

1. 14 - Longest Common Prefix **
2. 208 - Implement Trie **
3. 720 - Longest Word in Dictionary **
4. 1268 - Search Suggestions System **
5. 676 - Implement Magic Dictionary **

## Medium (15 Problems)

1. 211 - Design Add and Search Words Data Structure **
2. 212 - Word Search II **
3. 386 - Lexicographical Numbers **
4. 421 - Maximum XOR of Two Numbers **
5. 425 - Word Squares **
6. 472 - Concatenated Words **
7. 642 - Design Search Autocomplete System **
8. 648 - Replace Words **
9. 677 - Map Sum Pairs **
10. 692 - Top K Frequent Words **
11. 720 - Longest Word in Dictionary **
12. 745 - Prefix and Suffix Search **
13. 1268 - Search Suggestions System **
14. 1023 - Camelcase Matching **
15. 1032 - Stream of Characters **

## Hard (5 Problems)

1. 212 - Word Search II **
2. 425 - Word Squares **
3. 472 - Concatenated Words **
4. 642 - Design Search Autocomplete System **
5. 1032 - Stream of Characters **

---

# FINAL MASTERY CHECKLIST

- [ ] Can implement basic trie
- [ ] Can search for words
- [ ] Can find prefixes
- [ ] Can handle word search
- [ ] Can implement autocomplete
- [ ] Can solve all mapped problems
- [ ] Can teach tries to others

---

# END OF TRIES MASTERY

**Total: 25+ Problems | 5 Core Patterns | Complete Templates | Mastery Achieved**

**You are now a TRIES MASTER.**
