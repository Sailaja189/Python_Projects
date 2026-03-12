# Python Individual Projects Collection

A collection of 15 advanced Python projects demonstrating data structures, algorithms, and system design concepts.

---

## 📋 Projects Overview

### 1. LRU Cache Engine (`lru_cache.py`)
**Description:** Least Recently Used cache implementation with fixed capacity.

**Features:**
- `get(key)` - Retrieve value in O(1)
- `put(key, value)` - Insert/update in O(1)
- Automatic eviction of least recently used items
- Doubly linked list + HashMap implementation

**Usage:**
```python
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))  # Returns 1
cache.put(3, 3)      # Evicts key 2
print(cache.get(2))  # Returns -1 (not found)
```

---

### 2. Autocomplete System (`autocomplete.py`)
**Description:** Real-time autocomplete with frequency-based ranking.

**Features:**
- Trie data structure for efficient prefix search
- Insert words with frequency
- Return top-k suggestions
- Real-time updates

**Usage:**
```python
ac = AutocompleteSystem()
ac.insert("apple", 5)
ac.insert("app", 3)
ac.insert("application", 2)
print(ac.search("app", 3))  # Returns top 3 matches
```

---

### 3. File System Simulator (`filesystem.py`)
**Description:** Virtual file system with Unix-like commands.

**Features:**
- `mkdir` - Create directories
- `cd` - Change directory
- `ls` - List contents
- `touch` - Create files
- `rm` - Remove files/directories
- Disk quota management
- Permission system

**Usage:**
```python
fs = FileSystem(quota=1000)
fs.mkdir("docs")
fs.touch("file.txt", 20)
print(fs.ls())  # ['docs', 'file.txt']
fs.rm("file.txt")
```

---

### 4. Maze Solver & Generator (`maze_solver.py`)
**Description:** Random maze generation and shortest path solver.

**Features:**
- DFS-based random maze generation
- BFS shortest path solver
- Visual path display
- Customizable maze dimensions

**Usage:**
```python
maze = Maze(11, 11)
maze.generate()
maze.display()
path = maze.solve()
maze.display(path)  # Shows solution path
```

---

### 5. Mini Search Engine (`search_engine.py`)
**Description:** Text search engine with TF-IDF ranking.

**Features:**
- Index text files/documents
- Keyword search with relevance ranking
- TF-IDF scoring algorithm
- Phrase search support

**Usage:**
```python
se = SearchEngine()
se.index_file("doc1", "Python is a great programming language")
se.index_file("doc2", "Java is also a programming language")
results = se.search("python programming")
print(results)  # Ranked by relevance
```

---

### 6. Social Network Friend Graph (`social_network.py`)
**Description:** Social network with friendship management and analysis.

**Features:**
- Add users and friendships
- Find mutual friends
- Shortest connection path (BFS)
- Friend recommendations based on mutual connections

**Usage:**
```python
sn = SocialNetwork()
sn.add_user("Alice")
sn.add_user("Bob")
sn.add_friendship("Alice", "Bob")
print(sn.mutual_friends("Alice", "Bob"))
print(sn.shortest_path("Alice", "Eve"))
print(sn.friend_recommendations("Alice"))
```

---

### 7. Mini Git (Version Control) (`mini_git.py`)
**Description:** Simplified version control system.

**Features:**
- `add` - Stage files
- `commit` - Create commits with SHA hash
- `checkout` - Switch to specific commit
- `branch` - Create branches
- Store file history as DAG
- Branch support

**Usage:**
```python
git = MiniGit()
git.add("file1.txt", "Hello World")
git.commit("Initial commit")
print(git.log())
git.branch("feature")
git.switch_branch("feature")
```

---

### 8. Log Analyzer (`log_analyzer.py`)
**Description:** Parse and analyze large log files.

**Features:**
- Parse log files with IP extraction
- Top-k frequent IPs
- Anomaly detection (threshold-based)
- Real-time streaming with sliding window
- Pattern search with regex

**Usage:**
```python
analyzer = LogAnalyzer()
analyzer.parse_log("192.168.1.1 - GET /index.html 200")
print(analyzer.top_k_ips(10))
print(analyzer.detect_anomalies(threshold=100))
print(analyzer.search_pattern("401"))
```

---

### 9. Spell Checker (`spell_checker.py`)
**Description:** Spell checking with intelligent suggestions.

**Features:**
- Dictionary-based checking
- Levenshtein distance algorithm
- Suggest corrections with ranking
- Context-based ranking

**Usage:**
```python
checker = SpellChecker()
checker.load_dictionary(["hello", "world", "python"])
print(checker.is_correct("hello"))  # True
print(checker.suggest_corrections("helo"))  # ['hello']
print(checker.context_rank("wrld", ["hello", "world"]))
```

---

### 10. Sudoku Solver (`sudoku_solver.py`)
**Description:** Solve and generate Sudoku puzzles.

**Features:**
- Backtracking algorithm solver
- Fast constraint pruning
- Random puzzle generator
- Difficulty levels

**Usage:**
```python
sudoku = SudokuSolver()
sudoku.generate(difficulty=30)
sudoku.display()
sudoku.solve()
sudoku.display()  # Shows solved puzzle
```

---

### 11. Expression Evaluator (`expression_evaluator.py`)
**Description:** Mathematical expression parser and evaluator.

**Features:**
- Infix to postfix conversion
- Evaluate expressions
- Support parentheses and operator precedence
- Variables and functions (sin, cos, sqrt)
- Power operator (^)

**Usage:**
```python
evaluator = ExpressionEvaluator()
print(evaluator.evaluate("3 + 5 * 2"))  # 13
print(evaluator.evaluate("(3 + 5) * 2"))  # 16
evaluator.set_variable('x', 10)
print(evaluator.evaluate("x * 2 + 5"))  # 25
```

---

### 12. Task Scheduler (`task_scheduler.py`)
**Description:** CPU task scheduling with cooldown periods.

**Features:**
- Calculate minimum execution time
- Task scheduling with cooldown constraints
- Real-time execution simulation
- Multi-core simulation
- Greedy heap-based algorithm

**Usage:**
```python
scheduler = TaskScheduler(cooldown=2)
tasks = ['A', 'A', 'A', 'B', 'B', 'B']
print(scheduler.min_time(tasks))
schedule, time = scheduler.schedule(tasks)
cores, time = scheduler.multicore_schedule(tasks, cores=2)
```

---

### 13. Custom Memory Allocator (`memory_allocator.py`)
**Description:** Simulate dynamic memory allocation.

**Features:**
- `malloc(size)` - Allocate memory
- `free(address)` - Deallocate memory
- Fragmentation handling
- First-fit strategy
- Best-fit strategy
- Block merging

**Usage:**
```python
allocator = MemoryAllocator(1024)
addr1 = allocator.malloc(100, 'first-fit')
addr2 = allocator.malloc(200, 'best-fit')
allocator.display()
allocator.free(addr1)
```

---

### 14. URL Shortener Backend (`url_shortener.py`)
**Description:** URL shortening service with analytics.

**Features:**
- Short ↔ long URL mapping (MD5 hash-based)
- Expiry time support
- Rate limiting per IP
- Click analytics
- Collision handling

**Usage:**
```python
shortener = URLShortener()
short, status = shortener.shorten("https://example.com/very/long/url", 
                                   user_ip="192.168.1.1")
long = shortener.expand(short)
print(shortener.get_analytics(short))
```

---

### 15. Stock Price Analyzer (`stock_analyzer.py`)
**Description:** Analyze stock price data and trends.

**Features:**
- Next greater price (monotonic stack)
- Max profit calculation (single transaction)
- Max profit (multiple transactions)
- Moving averages (sliding window)
- Stream processing

**Usage:**
```python
analyzer = StockAnalyzer()
prices = [100, 80, 60, 70, 60, 75, 85]
for price in prices:
    analyzer.add_price(price)
print(analyzer.next_greater_price())
print(analyzer.max_profit())
print(analyzer.moving_average(window=3))
```

---

## 🚀 Running the Projects

Each project is self-contained and can be run independently:

```bash
python lru_cache.py
python autocomplete.py
python filesystem.py
# ... and so on
```

---

## 📚 Key Concepts Demonstrated

| Project | Data Structures | Algorithms | Concepts |
|---------|----------------|------------|----------|
| LRU Cache | HashMap, Doubly Linked List | - | Cache Design |
| Autocomplete | Trie | DFS | Prefix Search |
| File System | Tree | - | System Design |
| Maze Solver | Grid, Queue | DFS, BFS | Graph Traversal |
| Search Engine | Inverted Index | TF-IDF | Information Retrieval |
| Social Network | Graph (Adjacency List) | BFS | Graph Algorithms |
| Mini Git | DAG, HashMap | - | Version Control |
| Log Analyzer | HashMap, Heap | Streaming | Data Processing |
| Spell Checker | Set | Levenshtein Distance | String Algorithms |
| Sudoku Solver | 2D Array | Backtracking | Constraint Satisfaction |
| Expression Evaluator | Stack | Shunting Yard | Parsing |
| Task Scheduler | Heap, Queue | Greedy | Scheduling |
| Memory Allocator | Linked List | First-fit, Best-fit | Memory Management |
| URL Shortener | HashMap | Hashing | System Design |
| Stock Analyzer | Stack, Queue | Sliding Window | Time Series |

---

## 🛠️ Requirements

- Python 3.6+
- No external dependencies (all projects use standard library only)

---

## 📖 Learning Outcomes

- **Data Structures:** Trees, Graphs, Heaps, Stacks, Queues, Hash Tables
- **Algorithms:** BFS, DFS, Backtracking, Dynamic Programming, Greedy
- **System Design:** Caching, Rate Limiting, Indexing, Version Control
- **Problem Solving:** Real-world applications of DSA concepts

---

## 💡 Tips for Learning

1. **Start Simple:** Begin with LRU Cache or Spell Checker
2. **Understand First:** Read the code before running
3. **Modify & Experiment:** Change parameters and observe behavior
4. **Add Features:** Extend projects with new functionality
5. **Optimize:** Try to improve time/space complexity

---

## 📝 License

Free to use for educational purposes.

---

## 🤝 Contributing

Feel free to:
- Add new features
- Optimize existing code
- Fix bugs
- Add more test cases
- Improve documentation

---

## 📧 Contact

For questions or suggestions, feel free to reach out!

---

**Happy Coding! 🎉**
