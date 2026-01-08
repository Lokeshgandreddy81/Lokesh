# System Design – Scalable System Engineering

Complete Guide to Building Scalable Systems

---

## 1. Load Balancing

**Core Concepts:**
- Distributing incoming requests across multiple servers
- Ensures high availability and reliability
- Prevents any single server from becoming a bottleneck

### Side Topics

#### Reverse Proxy
- Acts as an intermediary between clients and servers
- Hides internal server architecture
- Provides SSL termination, compression, and caching

#### Round Robin
- Simplest load balancing algorithm
- Distributes requests sequentially to each server
- Equal distribution but doesn't account for server load

#### NGINX
- High-performance web server and reverse proxy
- Event-driven architecture
- Widely used for load balancing and serving static content

#### HAProxy
- Reliable, high-performance TCP/HTTP load balancer
- Advanced health checking
- Session persistence and SSL termination

**Key Principles:**
- Health checks to remove unhealthy servers
- Session persistence (sticky sessions) when needed
- Multiple load balancer tiers (application, database)

---

## 2. API Design

**Core Concepts:**
- RESTful principles for scalable APIs
- HTTP methods and status codes
- Authentication and rate limiting

### Side Topics

#### REST (Representational State Transfer)
- Stateless client-server architecture
- Resource-based URLs
- Standard HTTP methods (GET, POST, PUT, DELETE)

#### HTTP Methods
- **GET**: Retrieve data (idempotent)
- **POST**: Create new resources
- **PUT**: Update entire resource (idempotent)
- **PATCH**: Partial updates
- **DELETE**: Remove resources (idempotent)

#### Status Codes
- **2xx**: Success (200 OK, 201 Created, 204 No Content)
- **3xx**: Redirection (301 Moved, 304 Not Modified)
- **4xx**: Client Error (400 Bad Request, 401 Unauthorized, 404 Not Found)
- **5xx**: Server Error (500 Internal, 503 Service Unavailable)

#### JWT (JSON Web Tokens)
- Stateless authentication mechanism
- Self-contained token with claims
- Signed tokens for integrity verification

#### Rate Limiting
- Protect APIs from abuse
- Token bucket or sliding window algorithms
- Per-user or per-IP limits

**Best Practices:**
- Version your APIs (v1, v2)
- Use pagination for large datasets
- Implement proper error handling
- Document with OpenAPI/Swagger

---

## 3. Caching

**Core Concepts:**
- Store frequently accessed data in fast storage
- Reduce database load
- Improve response times

### Side Topics

#### Redis
- In-memory data structure store
- Supports strings, lists, sets, sorted sets, hashes
- Persistence options (RDB, AOF)

#### CDN (Content Delivery Network)
- Geographically distributed servers
- Cache static content closer to users
- Reduce latency and bandwidth

#### TTL (Time To Live)
- Expiration time for cached data
- Balance between freshness and performance
- Cache invalidation strategies

#### LRU (Least Recently Used)
- Cache eviction policy
- Remove least recently accessed items when cache is full
- Efficient for temporal locality

#### Write-Through vs Write-Back
- **Write-Through**: Write to cache and database simultaneously
  - Data consistency guaranteed
  - Higher write latency
  
- **Write-Back**: Write to cache first, then asynchronously to database
  - Better write performance
  - Risk of data loss on cache failure

**Caching Strategies:**
- Cache-aside (lazy loading)
- Write-through
- Write-behind (write-back)
- Refresh-ahead

---

## 4. Databases

**Core Concepts:**
- Choose appropriate database type
- Understand replication and sharding
- Optimize with indexes

### Side Topics

#### SQL vs NoSQL

**SQL (Relational):**
- ACID transactions
- Structured schema
- Complex queries with JOINs
- Examples: PostgreSQL, MySQL, SQL Server

**NoSQL (Non-relational):**
- **Document**: MongoDB, CouchDB
- **Key-Value**: Redis, DynamoDB
- **Column-family**: Cassandra, HBase
- **Graph**: Neo4j, ArangoDB

#### Replication
- **Master-Slave**: One master, multiple read replicas
- **Master-Master**: Multiple masters (bidirectional)
- **Multi-Master**: Multiple write nodes
- Improves availability and read scalability

#### Sharding
- Horizontal partitioning of data
- Distribute data across multiple servers
- Shard key selection is critical
- Strategies: Range, Hash, Directory-based

#### Indexes
- Speed up query performance
- B-tree indexes for range queries
- Hash indexes for equality queries
- Composite indexes for multi-column queries
- Trade-off: Storage space vs query speed

**Database Design Principles:**
- Normalize for consistency
- Denormalize for read performance
- Use connection pooling
- Implement read replicas for scale

---

## 5. Message Queues

**Core Concepts:**
- Asynchronous communication between services
- Decouple producers and consumers
- Handle traffic spikes gracefully

### Side Topics

#### Kafka
- Distributed event streaming platform
- High throughput, fault-tolerant
- Topics, partitions, consumer groups
- Persistence and replay capabilities

#### RabbitMQ
- Message broker using AMQP protocol
- Supports multiple messaging patterns
- Exchange, queue, binding concepts
- Good for task queues

#### Pub/Sub (Publish-Subscribe)
- Decoupled messaging pattern
- Publishers send messages without knowing subscribers
- Topics/channels for message routing
- Examples: Google Pub/Sub, AWS SNS

#### Async Jobs
- Background job processing
- Long-running tasks don't block API responses
- Retry mechanisms and dead letter queues
- Examples: Celery, Sidekiq, Bull

**Use Cases:**
- Event-driven architectures
- Microservices communication
- Background job processing
- Real-time data streaming

---

## 6. Statelessness

**Core Concepts:**
- Design systems to be stateless
- Store state in external systems
- Enables horizontal scaling

### Side Topics

#### Stateless vs Stateful

**Stateless:**
- No server-side session state
- Each request contains all needed information
- Servers are interchangeable
- Scales horizontally easily

**Stateful:**
- Server maintains client session state
- Server must be remembered between requests
- Harder to scale (sticky sessions required)
- Examples: Traditional session-based auth

#### Session Tokens
- Store session data in tokens (JWT)
- Tokens sent with each request
- No server-side session storage needed
- Enables stateless authentication

**Best Practices:**
- Use JWT or OAuth tokens
- Store session data in Redis if needed
- Avoid server-side session storage
- Design APIs to be stateless

---

## 7. Monolith vs Microservices

**Core Concepts:**
- Architecture patterns for application design
- Trade-offs between simplicity and scalability
- Communication patterns

### Side Topics

#### Monolith
- Single deployable unit
- All functionality in one codebase
- Simple development and deployment
- Harder to scale individual components

#### Microservices
- Small, independent services
- Each service has its own database
- Independent deployment
- Better scalability and fault isolation

#### API Gateway
- Single entry point for all client requests
- Routes requests to appropriate microservices
- Handles authentication, rate limiting, routing
- Examples: Kong, AWS API Gateway, Zuul

#### Service Split Strategies
- Domain-driven design (DDD)
- Single responsibility principle
- Database per service
- Independent deployment units

#### Communication Patterns
- **Synchronous**: REST, gRPC
- **Asynchronous**: Message queues, Event streaming
- **Service Mesh**: Istio, Linkerd (advanced)

**When to Use:**
- **Monolith**: Small teams, simple apps, rapid development
- **Microservices**: Large teams, complex domains, need independent scaling

---

## 8. High-Level Architecture

**Core Concepts:**
- Design scalable system architectures
- Visualize system components
- Identify scaling bottlenecks

### Side Topics

#### Boxes & Arrows Diagrams
- Visual representation of system components
- Show data flow and dependencies
- Identify potential bottlenecks
- Tools: Draw.io, Lucidchart, Excalidraw

#### Traffic Flow
- Client → Load Balancer → Application Servers → Database
- CDN for static content
- Message queues for async processing
- Caching layers at multiple levels

#### Scaling Points
- **Horizontal Scaling**: Add more servers (scale out)
- **Vertical Scaling**: Increase server resources (scale up)
- Identify bottlenecks (CPU, memory, I/O, database)
- Scale each component independently

**Architecture Layers:**
1. **Client Layer**: Web, mobile apps
2. **CDN**: Static content delivery
3. **Load Balancer**: Request distribution
4. **Application Layer**: Business logic
5. **Cache Layer**: Redis, Memcached
6. **Database Layer**: SQL, NoSQL, Read replicas
7. **Message Queue**: Async processing
8. **Storage**: Object storage, file systems

**Design Process:**
1. Clarify requirements (scale, features)
2. Estimate capacity (QPS, storage)
3. Design API
4. Design database schema
5. Design high-level architecture
6. Identify bottlenecks
7. Scale the design

---

# System Design Checklist

## Requirements Gathering
- [ ] Functional requirements
- [ ] Non-functional requirements (scale, latency)
- [ ] Read/write ratio
- [ ] Data size estimates

## Capacity Estimation
- [ ] QPS (Queries Per Second)
- [ ] Storage requirements
- [ ] Bandwidth requirements
- [ ] Memory requirements

## API Design
- [ ] RESTful endpoints
- [ ] Request/response formats
- [ ] Error handling
- [ ] Rate limiting

## Database Design
- [ ] Schema design
- [ ] Indexing strategy
- [ ] Sharding strategy
- [ ] Replication strategy

## High-Level Design
- [ ] Component diagram
- [ ] Data flow diagram
- [ ] Identify bottlenecks
- [ ] Scaling strategy

## Detailed Design
- [ ] Load balancing strategy
- [ ] Caching strategy
- [ ] Database optimization
- [ ] Monitoring and logging

---

# Common System Design Patterns

## 1. Client-Server Pattern
- Centralized server serves multiple clients
- Simple but single point of failure

## 2. Multi-Tier Architecture
- Presentation, Application, Database tiers
- Separates concerns, easier to scale

## 3. Microservices Architecture
- Small, independent services
- Better scalability and fault isolation

## 4. Event-Driven Architecture
- Services communicate via events
- Loose coupling, highly scalable

## 5. CQRS (Command Query Responsibility Segregation)
- Separate read and write models
- Optimize each independently

---

# Scalability Principles

1. **Horizontal Scaling**: Add more machines
2. **Vertical Scaling**: Increase machine resources
3. **Load Balancing**: Distribute traffic
4. **Caching**: Reduce database load
5. **Database Optimization**: Indexes, query optimization
6. **Asynchronous Processing**: Use queues
7. **CDN**: Cache static content
8. **Database Sharding**: Distribute data
9. **Read Replicas**: Scale reads
10. **Stateless Design**: Enable horizontal scaling

---

# System Design Interview Tips

1. **Clarify Requirements**: Ask questions
2. **Estimate Scale**: Back-of-envelope calculations
3. **Design API**: RESTful endpoints
4. **Database Schema**: Tables and relationships
5. **High-Level Design**: Boxes and arrows
6. **Deep Dive**: Discuss bottlenecks
7. **Scale**: Handle millions of users
8. **Trade-offs**: Discuss pros and cons

---

*End of System Design Guide*
