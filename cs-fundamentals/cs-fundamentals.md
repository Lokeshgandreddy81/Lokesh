# CS Fundamentals — Complete Guide

Operating Systems + Computer Networks + DBMS

Complete coverage for MAANG interview preparation

---

# Table of Contents

1. [Operating Systems (OS)](#operating-systems-os)
2. [Computer Networks (CN)](#computer-networks-cn)
3. [Database Management Systems (DBMS)](#database-management-systems-dbms)
4. [Integration of OS + CN + DBMS in Interviews](#integration-of-os--cn--dbms-in-interviews)
5. [Capstone Projects](#capstone-projects)
6. [8-Week Execution Plan](#8-week-execution-plan)

---

## Operating Systems (OS)

**Rating: 9/10** | Focus: Concurrency, Memory, Scheduling — Core Interview Areas

### Topics Covered

#### 1. Processes & Threads

**Process Management:**
- **Process Lifecycle**: Creation, Termination, Execution
- **PCB (Process Control Block)**: Data structure storing process information
  - Process state
  - Program counter
  - CPU registers
  - Memory management info
  - I/O status
- **Context Switching**: Saving/restoring process state
  - Overhead considerations
  - When context switches occur

**Threads:**
- **Threads vs Processes**: 
  - Threads share memory space
  - Processes have separate memory
  - Threads are lightweight
- **Lightweight vs Heavyweight Threads**
  - User-level threads (lightweight)
  - Kernel-level threads (heavyweight)
- **Multi-threading Pitfalls:**
  - **Race Conditions**: Multiple threads access shared data
  - **Deadlocks**: Circular wait for resources
  - **Starvation**: Threads never get resources

#### 2. Concurrency & Synchronization

**Synchronization Mechanisms:**

**Locks:**
- Mutual exclusion
- Binary locks
- Reentrant locks

**Semaphores:**
- Counting semaphore (non-negative integer)
- Binary semaphore (0 or 1)
- Operations: wait() and signal()
- Example: Producer-Consumer problem

**Monitors:**
- High-level synchronization construct
- Mutual exclusion built-in
- Condition variables for waiting/signaling

**Condition Variables:**
- Allow threads to wait until condition is met
- Used with mutexes
- Operations: wait(), signal(), broadcast()

**Deadlocks:**
- **Coffman Conditions** (all must be true for deadlock):
  1. Mutual Exclusion
  2. Hold and Wait
  3. No Preemption
  4. Circular Wait

**Deadlock Handling:**
- **Prevention**: Break one of Coffman conditions
- **Avoidance**: Banker's algorithm
- **Detection**: Resource allocation graph
- **Recovery**: Process termination or resource preemption

**Scheduling Algorithms:**
- **FCFS (First Come First Served)**: Non-preemptive, simple
- **SJF (Shortest Job First)**: Minimizes average waiting time
  - Preemptive: SRTF (Shortest Remaining Time First)
- **Priority Scheduling**: Based on priority values
- **RR (Round Robin)**: Time-slice based, preemptive
- **MLFQ (Multi-Level Feedback Queue)**: Multiple queues, priority-based

**Scheduling Criteria:**
- CPU utilization
- Throughput
- Turnaround time
- Waiting time
- Response time

#### 3. Memory Management

**Paging:**
- Divide memory into fixed-size pages
- Divide process into equal-size page frames
- Page table maps virtual to physical addresses
- Advantages: No external fragmentation
- Disadvantages: Internal fragmentation, overhead

**Segmentation:**
- Divide memory into variable-size segments
- Logical division (code, data, stack)
- Segment table with base and limit
- Advantages: Logical organization
- Disadvantages: External fragmentation

**Virtual Memory:**
- Allows processes larger than physical memory
- Demand paging: Load pages only when needed
- Page tables with valid/invalid bits

**Page Replacement Algorithms:**
- **FIFO (First In First Out)**: Replace oldest page
- **LRU (Least Recently Used)**: Replace least recently used page
- **Optimal**: Replace page that won't be used longest (theoretical)
- **LFU (Least Frequently Used)**: Replace least frequently used
- **Clock/Second Chance**: Circular buffer with reference bit

**Page Table Structures:**
- Hierarchical page tables
- Hashed page tables
- Inverted page tables

**Thrashing:**
- Excessive page faulting
- Process spends more time paging than executing
- **Working Set Model**: Keep pages in memory that are actively used
- Solution: Increase RAM or reduce degree of multiprogramming

#### 4. File Systems & I/O

**File Descriptors:**
- Unique identifier for open files
- Per-process file descriptor table
- Standard: stdin (0), stdout (1), stderr (2)

**Inodes (Index Nodes):**
- Metadata structure for files
- Stores file permissions, size, location
- Unix/Linux file system structure
- Direct and indirect blocks

**Journaling:**
- Log file system changes
- Faster recovery after crash
- Examples: ext3, ext4, NTFS

**Disk Scheduling:**
- **FCFS**: First come first served
- **SSTF (Shortest Seek Time First)**: Minimize seek time
- **SCAN (Elevator Algorithm)**: Move in one direction, then reverse
- **C-SCAN (Circular SCAN)**: Only one direction, return to start
- **LOOK**: Like SCAN but stops at last request
- **C-LOOK**: Like C-SCAN but stops at last request

**Buffering:**
- Temporary storage for data
- Reduces I/O operations
- Improves performance

**Caching:**
- Store frequently accessed data
- Multiple levels (CPU cache, disk cache)
- Cache replacement policies

**Spooling:**
- Simultaneous Peripheral Operations On-line
- Queue print jobs or other I/O operations
- Allows overlap of I/O with computation

#### 5. OS in Practice

**Linux Commands:**

**Process Management:**
```bash
ps          # List processes
ps aux      # All processes with details
top         # Real-time process monitor
htop        # Enhanced top
kill PID    # Terminate process
killall name # Kill by name
pkill       # Kill by pattern
```

**System Information:**
```bash
uname -a    # System information
free -h     # Memory usage
df -h       # Disk usage
du -h       # Directory usage
lscpu       # CPU information
```

**Process Control:**
```bash
fork()      # Create child process
exec()      # Replace process image
pthread_create() # Create thread
```

**Case Study: How OS Handles `ls` or `cat file.txt` Internally**

1. **Command Execution:**
   - Shell receives command
   - Parses command and arguments
   - Calls `fork()` to create child process

2. **File System Lookup:**
   - Resolve path (absolute/relative)
   - Traverse directory structure
   - Check permissions

3. **For `ls`:**
   - Read directory entries
   - Retrieve file metadata from inodes
   - Format and display output

4. **For `cat file.txt`:**
   - Open file (system call: `open()`)
   - Read file blocks (system call: `read()`)
   - Write to stdout (system call: `write()`)
   - Close file (system call: `close()`)

5. **I/O Operations:**
   - System calls transition to kernel mode
   - File system driver handles I/O
   - Buffer management and disk scheduling

### Missing / Improve Topics

**Virtualization Concepts:**
- Hypervisors (Type 1, Type 2)
- Virtual machines
- Paravirtualization
- Hardware-assisted virtualization

**Containerization (Docker Basics):**
- Containers vs VMs
- Docker architecture
- Namespaces and cgroups
- Container orchestration basics

**File System Internals in Depth:**
- ext4 structure
- B-tree directories
- Block allocation strategies
- Journaling internals

**OS Security Models and Access Control:**
- Access control lists (ACLs)
- Capability-based security
- Mandatory access control (MAC)
- Discretionary access control (DAC)

---

## Computer Networks (CN)

**Rating: 7.5/10** | Focus: Layers, Protocols, Scaling — Common Interview Hot Spots

### Topics Covered

#### 1. Networking Fundamentals

**Network Models:**
- **OSI Model** (7 Layers):
  1. Physical Layer
  2. Data Link Layer
  3. Network Layer
  4. Transport Layer
  5. Session Layer
  6. Presentation Layer
  7. Application Layer

- **TCP/IP Model** (4 Layers):
  1. Network Interface (Link)
  2. Internet (Network)
  3. Transport
  4. Application

**Encapsulation & De-encapsulation:**
- Data wrapped with headers at each layer
- Headers removed at destination
- Each layer adds its own header

**IPv4 vs IPv6:**
- **IPv4**: 32-bit addresses (4.3 billion addresses)
- **IPv6**: 128-bit addresses (3.4×10³⁸ addresses)
- IPv6 improvements: Larger address space, built-in security, simplified headers

**IP Addressing:**
- Classes (A, B, C, D, E)
- CIDR (Classless Inter-Domain Routing)
- Private vs Public IPs

**NAT (Network Address Translation):**
- Translate private IPs to public IPs
- Allows multiple devices to share one public IP
- Types: Static, Dynamic, PAT (Port Address Translation)

**Subnetting:**
- Divide network into smaller subnets
- Subnet masks
- Calculate network, broadcast, host addresses
- Example: 192.168.1.0/24

#### 2. Transport Layer

**TCP (Transmission Control Protocol):**

**Features:**
- Connection-oriented
- Reliable delivery
- Ordered delivery
- Flow control
- Congestion control

**3-Way Handshake:**
1. Client sends SYN
2. Server responds with SYN-ACK
3. Client sends ACK

**4-Way Termination:**
1. Client sends FIN
2. Server sends ACK
3. Server sends FIN
4. Client sends ACK

**Flow Control:**
- Sliding window protocol
- Receiver advertises window size
- Prevents sender from overwhelming receiver

**Congestion Control:**
- Slow start
- Congestion avoidance
- Fast retransmit
- Fast recovery

**TCP Fast Open:**
- Send data in SYN packet
- Reduce latency for subsequent requests
- One RTT saved

**UDP (User Datagram Protocol):**

**Features:**
- Connectionless
- Unreliable (no guarantee)
- Low overhead
- Fast transmission

**TCP vs UDP Comparison:**

| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented | Connectionless |
| Reliability | Reliable | Unreliable |
| Ordering | Ordered | No ordering |
| Speed | Slower | Faster |
| Overhead | Higher | Lower |
| Use Cases | HTTP, Email, File Transfer | DNS, Streaming, Gaming |

**QUIC (Quick UDP Internet Connections):**
- Built on UDP
- Used by HTTP/3
- Multiple streams, encryption built-in
- Faster connection establishment

**Error Detection:**
- **Checksums**: Simple error detection
- **CRC (Cyclic Redundancy Check)**: More robust
- Used at multiple layers

**Retransmission:**
- TCP retransmits lost packets
- Timeout-based or duplicate ACK-based
- Exponential backoff

#### 3. Application Layer

**DNS Resolution Flow:**
1. Check local cache
2. Check hosts file
3. Query local DNS server
4. Query root DNS servers
5. Query TLD (Top-Level Domain) servers
6. Query authoritative name servers
7. Cache result

**Record Types:**
- A: IPv4 address
- AAAA: IPv6 address
- CNAME: Canonical name
- MX: Mail exchange
- NS: Name server

**HTTP Versions:**

**HTTP/1.1:**
- Persistent connections
- Pipelining (limited)
- Head-of-line blocking

**HTTP/2:**
- Multiplexing (multiple streams)
- Header compression (HPACK)
- Server push
- Binary protocol

**HTTP/3:**
- Built on QUIC
- UDP-based
- Faster connection establishment
- Built-in encryption

**HTTPS & TLS Handshake:**
1. Client sends ClientHello
2. Server sends ServerHello + Certificate
3. Client verifies certificate
4. Key exchange (Diffie-Hellman)
5. Symmetric encryption established
6. Data encrypted with symmetric key

**Certificate Authorities (CAs):**
- Issue digital certificates
- Verify identity
- Chain of trust

**Asymmetric Encryption:**
- Public key encrypts
- Private key decrypts
- RSA, Elliptic Curve

**Protocols:**
- **gRPC**: Remote procedure calls, Protocol Buffers
- **WebSockets**: Full-duplex communication
- **REST**: Representational State Transfer
- **GraphQL**: Query language for APIs

#### 4. Routing & Switching

**IP Routing:**
- Forward packets to destination
- Routing tables
- Longest prefix matching

**ARP (Address Resolution Protocol):**
- Map IP to MAC address
- Broadcast request
- Cache ARP table

**DHCP (Dynamic Host Configuration Protocol):**
- Automatically assign IP addresses
- DORA process: Discover, Offer, Request, Acknowledgment

**BGP (Border Gateway Protocol):**
- Internet backbone routing
- Path vector protocol
- Inter-AS routing

**OSPF (Open Shortest Path First):**
- Link-state routing
- Intra-AS routing
- Dijkstra's algorithm

**Packet Switching vs Circuit Switching:**
- **Packet Switching**: Divide data into packets, route independently
- **Circuit Switching**: Dedicated path established (telephone)

**Load Balancing:**
- Distribute traffic across servers
- Algorithms: Round Robin, Least Connections, IP Hash
- Health checks

**Anycast Routing:**
- Same IP address on multiple servers
- Route to nearest server
- Used by CDNs, DNS

#### 5. Performance & Reliability

**CDN Principles:**
- **Cache Hierarchy**: Multiple cache levels
- **Edge Nodes**: Servers close to users
- **Content Replication**: Copies of content at edge
- Reduces latency and bandwidth

**Latency Sources:**
- **Propagation**: Time for signal to travel (speed of light)
- **Transmission**: Time to put data on wire
- **Queuing**: Time waiting in buffers
- **Processing**: Time to process packet

**QoS (Quality of Service):**
- Prioritize traffic
- Bandwidth allocation
- Traffic shaping

**Jitter:**
- Variation in packet delay
- Affects real-time applications
- Buffer to smooth jitter

**Packet Loss:**
- Packets dropped (congestion, errors)
- TCP handles with retransmission
- UDP doesn't handle (application must)

#### 6. Networks in Practice

**Network Tools:**

```bash
ping          # Test connectivity (ICMP)
ping -c 4 host # 4 packets
traceroute    # Path to destination
tracert       # Windows version
netstat       # Network statistics
netstat -an   # All connections
ss            # Modern netstat alternative
tcpdump       # Packet capture
wireshark     # GUI packet analyzer
nslookup      # DNS lookup
dig           # DNS lookup tool
ifconfig      # Network interface config
ip addr       # Modern ifconfig
route         # Routing table
ip route      # Modern route
```

**Debugging: Why Can't You Connect to a Server?**

1. **Check Network Connectivity:**
   ```bash
   ping server.com
   ```

2. **Check DNS Resolution:**
   ```bash
   nslookup server.com
   dig server.com
   ```

3. **Check Port/Service:**
   ```bash
   telnet server.com 80
   nc -zv server.com 80
   ```

4. **Check Firewall:**
   - Local firewall rules
   - Server firewall rules
   - Network firewall

5. **Check Routing:**
   ```bash
   traceroute server.com
   ```

6. **Check Application:**
   - Is service running?
   - Check logs
   - Check configuration

### Missing / Improve Topics

**Application Layer Protocols:**
- **HTTP/HTTPS**: Web protocols
- **DNS**: Domain Name System
- **SMTP**: Email sending
- **FTP**: File transfer
- **SSH**: Secure shell

**HTTP/2 & HTTP/3:**
- Covered above in detail

**Content Delivery Networks (CDN):**
- Covered above

**TLS/SSL Handshake:**
- Covered above

**Modern Networking:**
- **SDN (Software-Defined Networking)**: Centralized control plane
- **Cloud Networking**: VPCs, virtual networks
- **Network Functions Virtualization (NFV)**

**Network Security Basics:**
- Firewalls
- Intrusion Detection Systems (IDS)
- Intrusion Prevention Systems (IPS)
- VPNs (Virtual Private Networks)
- DDoS protection

---

## Database Management Systems (DBMS)

**Rating: 8.5/10** | Focus: SQL + NoSQL + Consistency Tradeoffs

### Topics Covered

#### 1. Relational DB Concepts

**Keys:**
- **Primary Key**: Unique identifier for row
- **Foreign Key**: Reference to another table's primary key
- **Candidate Key**: Can be primary key
- **Composite Key**: Multiple columns as key
- **Super Key**: Set of attributes that uniquely identify
- **Alternate Key**: Candidate keys not chosen as primary

**Normalization:**

**1NF (First Normal Form):**
- Atomic values (no repeating groups)
- Each column has single value

**2NF (Second Normal Form):**
- Must be 1NF
- No partial dependencies
- All non-key attributes fully depend on primary key

**3NF (Third Normal Form):**
- Must be 2NF
- No transitive dependencies
- Non-key attributes don't depend on other non-key attributes

**BCNF (Boyce-Codd Normal Form):**
- Must be 3NF
- Every determinant is candidate key
- Stricter than 3NF

**Normalization Trade-offs:**
- **Pros**: Reduces redundancy, prevents anomalies
- **Cons**: More tables, more JOINs, potential performance impact

**Joins:**

**Inner Join:**
```sql
SELECT * FROM A INNER JOIN B ON A.id = B.id;
```
- Returns matching rows only

**Left Outer Join:**
```sql
SELECT * FROM A LEFT JOIN B ON A.id = B.id;
```
- Returns all rows from A, matching from B

**Right Outer Join:**
```sql
SELECT * FROM A RIGHT JOIN B ON A.id = B.id;
```
- Returns all rows from B, matching from A

**Full Outer Join:**
```sql
SELECT * FROM A FULL OUTER JOIN B ON A.id = B.id;
```
- Returns all rows from both tables

**Self Join:**
```sql
SELECT e1.name, e2.name AS manager
FROM employees e1
JOIN employees e2 ON e1.manager_id = e2.id;
```

**Cross Join (Cartesian Product):**
```sql
SELECT * FROM A CROSS JOIN B;
```
- Every row from A with every row from B

**Indexing:**

**B-Tree Index:**
- Balanced tree structure
- O(log n) search time
- Good for range queries
- Default for most databases

**Hash Index:**
- O(1) average lookup
- Only equality comparisons
- No range queries

**Covering Index:**
- Contains all columns needed for query
- Avoids table lookup
- Faster queries

**Index Types:**
- Single column index
- Composite index
- Unique index
- Partial index

#### 2. Transactions (ACID Properties)

**ACID:**
- **Atomicity**: All or nothing
- **Consistency**: Valid state transitions
- **Isolation**: Concurrent transactions don't interfere
- **Durability**: Committed changes persist

**Isolation Levels:**

**Read Uncommitted:**
- Lowest isolation
- Dirty reads possible
- No locks on reads

**Read Committed:**
- No dirty reads
- Non-repeatable reads possible
- Default in most databases

**Repeatable Read:**
- No dirty reads
- No non-repeatable reads
- Phantom reads possible

**Serializable:**
- Highest isolation
- Transactions appear serial
- Most locking, slowest

**Isolation Level Trade-offs:**
- Higher isolation = more consistency, less concurrency
- Lower isolation = less consistency, more concurrency

**Concurrency Control:**

**Locks:**
- **Shared Lock (Read Lock)**: Multiple readers, no writers
- **Exclusive Lock (Write Lock)**: Only one writer, no readers

**Lock Granularity:**
- Table-level
- Row-level
- Page-level

**MVCC (Multi-Version Concurrency Control):**
- Multiple versions of data
- Readers don't block writers
- Writers don't block readers
- Used by PostgreSQL, MySQL InnoDB

**Deadlocks:**
- Circular wait for locks
- Detection: Wait-for graph
- Prevention: Order resources, timeout
- Resolution: Rollback one transaction

#### 3. Query Optimization

**SQL Execution Plan:**
- Database's plan to execute query
- Shows operations, join order, indexes used
- Use `EXPLAIN` or `EXPLAIN ANALYZE`

**Index Usage:**
- Index scan vs table scan
- Index-only scan (covering index)
- Index selectivity matters

**Query Rewrite:**
- Predicate pushdown
- Join reordering
- Subquery optimization

**Partitioning:**
- **Horizontal Partitioning**: Split rows (sharding)
- **Vertical Partitioning**: Split columns
- **Range Partitioning**: By value ranges
- **Hash Partitioning**: By hash function
- **List Partitioning**: By specific values

**Optimization Techniques:**
- Use indexes appropriately
- Avoid SELECT *
- Use LIMIT
- Optimize JOINs
- Use WHERE effectively
- Avoid functions in WHERE
- Use appropriate data types

**Hotspot: "How would you optimize a slow SQL query?"**

1. **Identify the Problem:**
   - Use EXPLAIN ANALYZE
   - Check execution time
   - Identify slow operations

2. **Check Indexes:**
   - Missing indexes?
   - Wrong index used?
   - Index not selective enough?

3. **Query Structure:**
   - Can it be simplified?
   - Unnecessary JOINs?
   - Subquery vs JOIN?

4. **Data Access Patterns:**
   - Full table scan?
   - Sequential scan?
   - Can use index?

5. **Optimize:**
   - Add indexes
   - Rewrite query
   - Use hints
   - Partition tables

#### 4. Advanced DB Topics

**CAP Theorem:**
- **Consistency**: All nodes see same data
- **Availability**: System remains operational
- **Partition Tolerance**: System continues despite network partitions

**Implications:**
- Can't have all three
- Must choose two
- CP: MongoDB, HBase
- AP: Cassandra, DynamoDB
- CA: Traditional SQL (single node)

**PACELC:**
- Extension of CAP
- If partitioned: choose Consistency or Availability
- Else: choose Latency or Consistency

**Replication:**

**Leader-Follower (Master-Slave):**
- One leader handles writes
- Followers handle reads
- Synchronous or asynchronous
- Read scaling, backup

**Multi-Leader:**
- Multiple leaders
- Conflict resolution needed
- Higher availability
- More complex

**Eventual Consistency:**
- Eventually all nodes agree
- Temporary inconsistencies OK
- Used by NoSQL databases

**Sharding & Partitioning Strategies:**
- **Horizontal Sharding**: Split by rows
- **Vertical Sharding**: Split by columns
- **Shard Key Selection**: Critical for distribution
- **Range Sharding**: By ranges
- **Hash Sharding**: By hash function
- **Directory-Based**: Lookup service

**Distributed Transactions:**
- **2PC (Two-Phase Commit)**:
  - Phase 1: Prepare (vote)
  - Phase 2: Commit or Abort
  - Blocking, not fault-tolerant

- **3PC (Three-Phase Commit)**:
  - Adds pre-commit phase
  - Less blocking
  - Still not fully fault-tolerant

#### 5. NoSQL & Modern DBs

**Types of NoSQL Databases:**

**Key-Value:**
- **Redis**: In-memory, fast, simple
- **DynamoDB**: AWS managed, scalable
- Use cases: Caching, sessions, counters

**Document:**
- **MongoDB**: JSON-like documents
- **CouchDB**: Document store
- Use cases: Content management, catalogs

**Wide-Column (Column-Family):**
- **Cassandra**: Distributed, highly available
- **HBase**: Hadoop-based
- Use cases: Time-series, IoT, analytics

**Graph:**
- **Neo4j**: Graph database
- **ArangoDB**: Multi-model
- Use cases: Social networks, recommendation engines

**Specialized Databases:**

**Time-Series:**
- **InfluxDB**: Optimized for time-series data
- **TimescaleDB**: PostgreSQL extension
- Use cases: IoT, monitoring, analytics

**Vector DBs:**
- **FAISS**: Facebook AI Similarity Search
- **Pinecone**: Managed vector database
- **Milvus**: Open-source vector database
- Use cases: Similarity search, ML embeddings, RAG

#### 6. DB in Practice

**SQL Query Examples:**

**Top-K Queries:**
```sql
SELECT * FROM products
ORDER BY price DESC
LIMIT 10;
```

**Complex Joins:**
```sql
SELECT u.name, o.total
FROM users u
INNER JOIN orders o ON u.id = o.user_id
WHERE o.date > '2024-01-01';
```

**Group By with Aggregation:**
```sql
SELECT category, COUNT(*), AVG(price)
FROM products
GROUP BY category
HAVING COUNT(*) > 10;
```

**Window Functions:**
```sql
SELECT name, salary,
       ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC) as rank
FROM employees;
```

**Common Window Functions:**
- ROW_NUMBER(): Sequential numbers
- RANK(): Rank with gaps
- DENSE_RANK(): Rank without gaps
- LAG()/LEAD(): Previous/next row
- SUM()/AVG() OVER(): Running totals

**Debugging:**

**Deadlocks:**
- Check deadlock logs
- Identify conflicting transactions
- Optimize transaction scope
- Use shorter transactions

**Long-Running Queries:**
- Check query execution plan
- Identify bottlenecks
- Check for missing indexes
- Consider query timeout

**Case Study: Design Instagram Feed DB Schema**

**Tables:**
```sql
-- Users
CREATE TABLE users (
    id BIGINT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP
);

-- Posts
CREATE TABLE posts (
    id BIGINT PRIMARY KEY,
    user_id BIGINT FOREIGN KEY REFERENCES users(id),
    image_url VARCHAR(500),
    caption TEXT,
    created_at TIMESTAMP,
    INDEX(user_id, created_at DESC)
);

-- Likes
CREATE TABLE likes (
    post_id BIGINT FOREIGN KEY REFERENCES posts(id),
    user_id BIGINT FOREIGN KEY REFERENCES users(id),
    created_at TIMESTAMP,
    PRIMARY KEY (post_id, user_id),
    INDEX(user_id)
);

-- Follows
CREATE TABLE follows (
    follower_id BIGINT FOREIGN KEY REFERENCES users(id),
    following_id BIGINT FOREIGN KEY REFERENCES users(id),
    created_at TIMESTAMP,
    PRIMARY KEY (follower_id, following_id)
);
```

**Query for Feed:**
```sql
SELECT p.*, u.username
FROM posts p
INNER JOIN users u ON p.user_id = u.id
WHERE p.user_id IN (
    SELECT following_id 
    FROM follows 
    WHERE follower_id = ?
)
ORDER BY p.created_at DESC
LIMIT 20;
```

### Missing / Improve Topics

**Advanced Transaction Management (Isolation Levels):**
- Covered above in detail

**Query Optimization Techniques:**
- Covered above

**Indexing Internals (B+ Trees, Hashing):**
- Covered above

**Distributed Databases:**
- Covered above (CAP, replication, sharding)

**NoSQL Database Basics:**
- Covered above

---

## Integration of OS + CN + DBMS in Interviews

### Where They Connect — High-Yield Areas for MAANG

#### OS + DBMS → Concurrency

**Locks:**
- OS: Mutexes, semaphores for process/thread synchronization
- DBMS: Row-level locks, table locks for transaction isolation
- Both: Prevent race conditions, ensure data integrity

**MVCC:**
- DBMS concept (PostgreSQL, MySQL)
- Similar to copy-on-write in OS
- Multiple versions for concurrent access

**Deadlocks:**
- OS: Circular wait for resources (files, memory)
- DBMS: Circular wait for locks
- Both: Same detection/prevention strategies

**Example Interview Question:**
"How does a database handle concurrent transactions? Compare with OS process synchronization."

#### CN + System Design → Scaling APIs

**Load Balancing:**
- Network layer: Distribute requests
- System design: Scale horizontally
- DNS-based, hardware, software load balancers

**CDNs:**
- Network: Reduce latency
- System design: Cache static content
- Edge servers closer to users

**DNS:**
- Network: Name resolution
- System design: Failover, load distribution
- Anycast routing for availability

**Example Interview Question:**
"Design a system to serve 1 million requests per second. How does networking play a role?"

#### DBMS + CN → Distributed Databases

**Replication:**
- DBMS: Data redundancy
- CN: Network communication for sync
- Network partitions affect consistency (CAP theorem)

**Sharding:**
- DBMS: Split data across servers
- CN: Network routing to correct shard
- Network latency considerations

**Consistency:**
- DBMS: ACID properties
- CN: Network delays affect consistency
- Eventual consistency in distributed systems

**Example Interview Question:**
"How does network partition affect database consistency? Explain CAP theorem."

#### OS + CN → Socket Programming

**Multi-threaded Servers:**
- OS: Threads for concurrent connections
- CN: Socket APIs for network communication
- Combine for scalable network servers

**I/O Models:**
- Blocking I/O
- Non-blocking I/O
- I/O multiplexing (select, poll, epoll)
- Async I/O

**Example Interview Question:**
"Design a web server. How do OS concepts (threads, I/O) interact with network protocols (HTTP, TCP)?"

#### End-to-End Case Study: "Design Twitter/WhatsApp"

**Twitter Design:**

**OS Components:**
- Process management for services
- Memory management for caching
- File system for media storage

**Network Components:**
- HTTP/HTTPS for API
- WebSocket for real-time updates
- CDN for media delivery
- Load balancing

**Database Components:**
- SQL for user data, tweets
- NoSQL for timelines, feeds
- Caching layer (Redis)
- Replication and sharding

**WhatsApp Design:**

**OS Components:**
- Process management for message queues
- Memory for message buffering
- File system for media

**Network Components:**
- WebSocket/Protocol buffers for messaging
- Push notifications
- Global infrastructure
- Low latency requirements

**Database Components:**
- Message storage (distributed)
- User data
- Group management
- Read/write optimization

---

## Capstone Projects

### 1. Implement Multithreaded Producer-Consumer with Semaphores

**Requirements:**
- Producer threads produce items
- Consumer threads consume items
- Bounded buffer
- Use semaphores for synchronization

**Implementation (Python):**
```python
import threading
import time
import random

class BoundedBuffer:
    def __init__(self, size):
        self.buffer = [None] * size
        self.size = size
        self.in_index = 0
        self.out_index = 0
        self.count = 0
        
        self.mutex = threading.Semaphore(1)  # Mutual exclusion
        self.empty = threading.Semaphore(size)  # Empty slots
        self.full = threading.Semaphore(0)  # Full slots
    
    def produce(self, item):
        self.empty.acquire()  # Wait for empty slot
        self.mutex.acquire()  # Enter critical section
        
        self.buffer[self.in_index] = item
        self.in_index = (self.in_index + 1) % self.size
        self.count += 1
        
        self.mutex.release()
        self.full.release()  # Signal item available
    
    def consume(self):
        self.full.acquire()  # Wait for item
        self.mutex.acquire()  # Enter critical section
        
        item = self.buffer[self.out_index]
        self.buffer[self.out_index] = None
        self.out_index = (self.out_index + 1) % self.size
        self.count -= 1
        
        self.mutex.release()
        self.empty.release()  # Signal slot empty
        
        return item

# Test
buffer = BoundedBuffer(10)

def producer():
    for i in range(20):
        buffer.produce(i)
        print(f"Produced: {i}")
        time.sleep(random.random())

def consumer():
    for i in range(20):
        item = buffer.consume()
        print(f"Consumed: {item}")
        time.sleep(random.random() * 2)

threading.Thread(target=producer).start()
threading.Thread(target=consumer).start()
```

### 2. Build TCP Client-Server Chat App in Python/Java

**Server (Python):**
```python
import socket
import threading

def handle_client(client_socket, address):
    print(f"Connection from {address}")
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if not message:
                break
            print(f"{address}: {message}")
            # Broadcast to other clients
            broadcast(message, client_socket)
        except:
            break
    client_socket.close()

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode())
            except:
                clients.remove(client)

clients = []
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 9999))
server.listen(5)

while True:
    client, address = server.accept()
    clients.append(client)
    thread = threading.Thread(target=handle_client, args=(client, address))
    thread.start()
```

**Client (Python):**
```python
import socket
import threading

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            print(message)
        except:
            break

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 9999))

thread = threading.Thread(target=receive_messages)
thread.start()

while True:
    message = input()
    client.send(message.encode())
```

### 3. Write SQL Queries on LeetCode DB Questions

**Common Patterns:**

**Ranking:**
```sql
SELECT name, salary,
       DENSE_RANK() OVER (ORDER BY salary DESC) as rank
FROM employees;
```

**Top N per Group:**
```sql
SELECT name, department, salary
FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) as rn
    FROM employees
) ranked
WHERE rn <= 3;
```

**Running Totals:**
```sql
SELECT date, sales,
       SUM(sales) OVER (ORDER BY date) as running_total
FROM sales;
```

**Self Joins:**
```sql
SELECT e1.name as employee, e2.name as manager
FROM employees e1
LEFT JOIN employees e2 ON e1.manager_id = e2.id;
```

### 4. Debug a Deadlock Scenario (Simulate in Java/C++)

**Java Example:**
```java
public class DeadlockDemo {
    private final Object resource1 = new Object();
    private final Object resource2 = new Object();
    
    public void method1() {
        synchronized (resource1) {
            System.out.println("Thread 1: Holding resource 1");
            try { Thread.sleep(100); } catch (Exception e) {}
            
            synchronized (resource2) {
                System.out.println("Thread 1: Holding resource 1 and 2");
            }
        }
    }
    
    public void method2() {
        synchronized (resource2) {
            System.out.println("Thread 2: Holding resource 2");
            try { Thread.sleep(100); } catch (Exception e) {}
            
            synchronized (resource1) {
                System.out.println("Thread 2: Holding resource 1 and 2");
            }
        }
    }
}
```

**Prevention:**
- Lock ordering (always lock in same order)
- Timeout on locks
- Deadlock detection

### 5. Design DB Schema + Query for E-commerce System

**Schema:**
```sql
-- Users
CREATE TABLE users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products
CREATE TABLE products (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0,
    category_id BIGINT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX(category_id),
    INDEX(price)
);

-- Categories
CREATE TABLE categories (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    parent_id BIGINT,
    FOREIGN KEY (parent_id) REFERENCES categories(id)
);

-- Orders
CREATE TABLE orders (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    status ENUM('pending', 'processing', 'shipped', 'delivered', 'cancelled'),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX(user_id, created_at)
);

-- Order Items
CREATE TABLE order_items (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    order_id BIGINT NOT NULL,
    product_id BIGINT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id),
    INDEX(order_id)
);
```

**Queries:**

**Top selling products:**
```sql
SELECT p.name, SUM(oi.quantity) as total_sold
FROM products p
INNER JOIN order_items oi ON p.id = oi.product_id
GROUP BY p.id, p.name
ORDER BY total_sold DESC
LIMIT 10;
```

**User order history:**
```sql
SELECT o.id, o.total, o.status, o.created_at,
       COUNT(oi.id) as item_count
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
WHERE o.user_id = ?
GROUP BY o.id
ORDER BY o.created_at DESC;
```

---

## 8-Week Execution Plan

### Week 1–2: Operating Systems

**Week 1:**
- Processes and threads
- Process lifecycle, PCB, context switching
- Threads vs processes
- Multi-threading pitfalls

**Week 2:**
- Concurrency and synchronization
- Locks, semaphores, monitors
- Deadlocks (Coffman conditions)
- Scheduling algorithms
- Memory management (paging, segmentation)
- Page replacement algorithms

**Practice:**
- Implement producer-consumer with semaphores
- Simulate deadlock scenario
- Study Linux commands

### Week 3–4: Computer Networks

**Week 3:**
- Network models (OSI, TCP/IP)
- IP addressing, subnetting, NAT
- TCP vs UDP
- TCP 3-way handshake, flow control, congestion control

**Week 4:**
- DNS resolution
- HTTP/1.1, HTTP/2, HTTP/3
- HTTPS and TLS handshake
- Routing (BGP, OSPF)
- CDN principles
- Network tools (ping, traceroute, wireshark)

**Practice:**
- Build TCP client-server chat app
- Debug network connectivity issues
- Study packet capture with Wireshark

### Week 5–6: Database Management Systems

**Week 5:**
- Relational DB concepts
- Keys (primary, foreign, candidate)
- Normalization (1NF to BCNF)
- SQL joins (inner, outer, self)
- Indexing (B-tree, hash)

**Week 6:**
- Transactions and ACID
- Isolation levels
- Concurrency control (locks, MVCC)
- Query optimization
- SQL practice (joins, window functions)

**Practice:**
- Solve LeetCode SQL problems
- Write complex queries
- Design database schemas

### Week 7: Advanced Topics & Integration

**Day 1-2: Distributed Databases**
- CAP theorem and PACELC
- Replication (leader-follower, multi-leader)
- Sharding strategies
- Distributed transactions (2PC, 3PC)

**Day 3-4: NoSQL & Modern DBs**
- Key-value (Redis)
- Document (MongoDB)
- Wide-column (Cassandra)
- Graph (Neo4j)
- Vector DBs (FAISS, Pinecone)

**Day 5-7: Integration Topics**
- OS + DBMS: Concurrency
- CN + System Design: Scaling
- DBMS + CN: Distributed systems
- OS + CN: Socket programming
- End-to-end case studies

### Week 8: Capstone Projects & Mock Interviews

**Projects:**
1. Multithreaded producer-consumer ✅
2. TCP client-server chat app ✅
3. SQL queries (20+ problems) ✅
4. Deadlock debugging ✅
5. E-commerce DB schema design ✅

**Mock Interview Preparation:**
- 20 mock interview questions covering:
  - OS: 7 questions
  - CN: 7 questions
  - DBMS: 6 questions

**Sample Questions:**

**OS:**
1. Explain the difference between process and thread.
2. What are the Coffman conditions for deadlock?
3. Compare and contrast different page replacement algorithms.
4. How does virtual memory work?
5. Explain the difference between mutex and semaphore.
6. Describe CPU scheduling algorithms and their trade-offs.
7. How does the OS handle system calls?

**CN:**
1. Explain the TCP 3-way handshake.
2. Compare TCP and UDP protocols.
3. How does DNS resolution work?
4. Explain HTTP/2 vs HTTP/1.1 improvements.
5. What is the TLS handshake process?
6. How do load balancers work?
7. Explain the OSI model layers.

**DBMS:**
1. Explain ACID properties with examples.
2. Compare different isolation levels.
3. How does indexing improve query performance?
4. Explain normalization up to BCNF.
5. What is the CAP theorem?
6. How would you optimize a slow SQL query?
7. Compare SQL vs NoSQL databases.

---

# Mastery Checklist

## Operating Systems
- [ ] Understand process and thread concepts
- [ ] Master synchronization mechanisms (locks, semaphores)
- [ ] Understand deadlock conditions and prevention
- [ ] Know CPU scheduling algorithms
- [ ] Master memory management (paging, segmentation, virtual memory)
- [ ] Understand page replacement algorithms
- [ ] Know file systems and I/O operations
- [ ] Can use Linux commands effectively

## Computer Networks
- [ ] Understand OSI and TCP/IP models
- [ ] Master IP addressing and subnetting
- [ ] Understand TCP vs UDP differences
- [ ] Know TCP handshake and flow control
- [ ] Understand DNS resolution flow
- [ ] Know HTTP versions (1.1, 2, 3)
- [ ] Understand TLS/SSL handshake
- [ ] Know routing protocols (BGP, OSPF)
- [ ] Understand CDN principles
- [ ] Can use network debugging tools

## Database Management Systems
- [ ] Master SQL fundamentals
- [ ] Understand normalization (1NF to BCNF)
- [ ] Can write complex joins and queries
- [ ] Understand indexing (B-tree, hash)
- [ ] Master ACID properties
- [ ] Understand isolation levels
- [ ] Know concurrency control (locks, MVCC)
- [ ] Can optimize SQL queries
- [ ] Understand CAP theorem
- [ ] Know replication and sharding
- [ ] Understand NoSQL database types
- [ ] Can design database schemas

## Integration
- [ ] Can explain OS-DBMS concurrency connections
- [ ] Can explain CN-System Design scaling connections
- [ ] Can explain DBMS-CN distributed systems connections
- [ ] Can design end-to-end systems (Twitter, WhatsApp)
- [ ] Can solve cross-domain problems

---

# Resources

## Books
- **Operating Systems**: "Operating System Concepts" by Silberschatz
- **Computer Networks**: "Computer Networking: A Top-Down Approach" by Kurose
- **Database Systems**: "Database System Concepts" by Silberschatz

## Online Resources
- LeetCode (SQL problems)
- GeeksforGeeks
- System Design Interview materials
- MIT OCW (Operating Systems, Computer Networks)

---

*Master CS Fundamentals. Ace MAANG Interviews.*
