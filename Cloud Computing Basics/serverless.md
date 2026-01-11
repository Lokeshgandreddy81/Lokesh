# Serverless & Event-Driven Architecture

## Serverless Overview

Serverless computing allows developers to run code without provisioning or managing servers. Cloud providers handle server management, scaling, and infrastructure, enabling developers to focus on application logic.

---

## Event-Driven Fundamentals

### Triggers, Events, Queues, Topics

**Event-Driven Architecture:**
- Applications respond to events
- Loose coupling between components
- Scalable and resilient
- Asynchronous processing

**Triggers:**
- HTTP requests (API Gateway, Cloud Functions)
- File uploads (S3, Cloud Storage)
- Database changes (DynamoDB Streams, Firestore triggers)
- Message queue messages (SQS, Pub/Sub)
- Scheduled events (CloudWatch Events, Cloud Scheduler)
- Cloud service events (EventBridge)

**Events:**
- Discrete occurrences in the system
- JSON payloads (typically)
- Event sources generate events
- Event handlers process events

**Queues:**
- Point-to-point messaging
- One consumer per message
- Examples: AWS SQS, Azure Queue Storage
- Use cases: Task processing, decoupling

**Topics (Pub/Sub):**
- Publish-subscribe messaging
- Multiple consumers per message
- Examples: AWS SNS, GCP Pub/Sub, Azure Service Bus
- Use cases: Notifications, fan-out patterns

**Event Sources:**
- S3 → Lambda (object creation/deletion)
- DynamoDB → Lambda (streams)
- API Gateway → Lambda (HTTP requests)
- CloudWatch Events → Lambda (scheduled/custom)
- EventBridge → Lambda (event bus)

---

## Serverless Compute

### Lambda, Cloud Functions, Scaling, Limits, Concurrency Controls

**AWS Lambda:**
- Event-driven compute service
- Supports: Node.js, Python, Java, Go, .NET, Ruby, Rust
- Execution environment: Up to 15 minutes, 10GB memory, 10GB ephemeral storage
- Pricing: Pay per request and compute time
- Cold starts and provisioned concurrency
- Integration with 200+ AWS services
- VPC integration for private resources
- Layers for shared code
- Environment variables and secrets

**GCP Cloud Functions:**
- Event-driven functions
- Gen 1: Traditional functions
- Gen 2: Built on Cloud Run (containers)
- Supports: Node.js, Python, Go, Java, .NET
- Execution: Up to 540 seconds (Gen 1), up to 60 minutes (Gen 2), 8GB memory
- Pricing: Invocations and compute time
- HTTP functions and background functions
- VPC connector for private resources

**Azure Functions:**
- Serverless compute service
- Supports: .NET, Node.js, Python, Java, PowerShell, C#
- Consumption plan vs Premium plan vs Dedicated plan
- Execution: 10 minutes (consumption), unlimited (premium)
- Pricing: Consumption (pay per use) vs Premium (always-on)
- Durable Functions for stateful workflows
- VNet integration for private resources

**Scaling:**
- Automatic scaling
- Scales from zero to thousands of concurrent executions
- Based on event rate
- No manual configuration needed
- Regional or global scale

**Limits:**
- **Execution Timeout:**
  - Lambda: 15 minutes
  - Cloud Functions Gen 1: 540 seconds
  - Cloud Functions Gen 2: 60 minutes
  - Azure Functions: 10 minutes (consumption), unlimited (premium)
- **Memory:**
  - Lambda: 128MB to 10GB
  - Cloud Functions: Up to 8GB
  - Azure Functions: 1.75GB to 14GB
- **Concurrent Executions:**
  - Lambda: 1000 (default, can increase)
  - Cloud Functions: Per-function limits
  - Azure Functions: Varies by plan
- **Request/Response Payload:**
  - Lambda: 6MB synchronous, 256KB asynchronous
  - Cloud Functions: 32MB (HTTP), 10MB (background)
  - Azure Functions: 100MB (HTTP trigger)

**Concurrency Controls:**
- **Reserved Concurrency:** Guaranteed capacity
- **Provisioned Concurrency:** Pre-warmed capacity (reduces cold starts)
- **Burst Concurrency:** Additional capacity above reserved
- **Per-Function Limits:** Control per function

---

## Orchestration

### Step Functions, Workflows, Durable Functions

**AWS Step Functions:**
- Serverless workflow orchestration
- State machines for coordinating functions
- Visual workflow builder
- Error handling and retries
- Parallel and sequential execution
- State management
- Express workflows (high-volume) vs Standard (long-running)
- Use cases: Data processing pipelines, order processing, workflows

**GCP Workflows:**
- Serverless workflow orchestration
- YAML or JSON workflow definitions
- Error handling and retries
- Parallel and sequential steps
- Integration with Cloud Functions, Cloud Run, APIs
- Use cases: API orchestration, data pipelines, workflows

**Azure Durable Functions:**
- Extension of Azure Functions
- Stateful workflows
- Function chaining, fan-out/fan-in, human interaction
- Orchestrator functions and activity functions
- Built-in checkpointing and replay
- Use cases: Long-running workflows, stateful processing

**Workflow Patterns:**
- **Sequential:** Step-by-step execution
- **Parallel:** Concurrent execution
- **Fan-out/Fan-in:** Distribute work, aggregate results
- **Conditional:** Branch based on conditions
- **Loops:** Repeat steps
- **Error Handling:** Retries, catch blocks

---

## Event Sources

### S3 → Lambda, Pub/Sub → Cloud Functions, EventBridge

**S3 → Lambda:**
- Object creation, deletion, restoration
- Event notifications → Lambda
- Use cases: Image processing, data transformation, backup
- Event types: PUT, POST, COPY, DELETE, etc.
- Filter by prefix/suffix

**DynamoDB Streams → Lambda:**
- Real-time stream of item-level changes
- INSERT, MODIFY, REMOVE events
- Process records in batches
- Use cases: Real-time analytics, replication, triggers

**API Gateway → Lambda:**
- HTTP/HTTPS requests
- RESTful APIs
- WebSocket APIs (Lambda for connection management)
- Request/response transformation
- Use cases: Backend APIs, webhooks, microservices

**CloudWatch Events / EventBridge → Lambda:**
- Scheduled events (cron expressions)
- Custom events
- AWS service events
- Cross-account events
- Use cases: Scheduled tasks, event routing, automation

**Pub/Sub → Cloud Functions (GCP):**
- Message queue triggers
- Topic subscriptions
- Pull or push delivery
- Use cases: Event processing, notifications, pipelines

**Event Grid → Azure Functions:**
- Event routing service
- Multiple event sources
- Event subscriptions
- Use cases: Event processing, automation, workflows

**Kafka Triggers:**
- Serverless Kafka consumers
- AWS: MSK (Managed Streaming for Apache Kafka) → Lambda
- GCP: Confluent Cloud → Cloud Functions
- Azure: Event Hubs → Azure Functions
- Use cases: Real-time streaming, data pipelines

---

## FaaS + API Gateway Integration

### Exposing Serverless APIs

**API Gateway Integration:**
- Expose serverless functions as HTTP APIs
- Request/response transformation
- Authentication and authorization
- Rate limiting and throttling
- API versioning
- Caching
- Custom domains and SSL certificates

**AWS API Gateway:**
- REST APIs, HTTP APIs, WebSocket APIs
- Integration types: Lambda, HTTP, AWS services, Mock
- Request/response mapping templates
- API keys, IAM, Cognito, Lambda authorizers
- Usage plans and API keys
- Integration with Lambda, CloudFront, WAF

**GCP Cloud Endpoints / API Gateway:**
- API management platform
- OpenAPI specification
- Authentication (API keys, OAuth, JWT)
- Rate limiting and quotas
- Monitoring and logging
- Integration with Cloud Functions, Cloud Run

**Azure API Management:**
- Full API lifecycle management
- Multiple protocols (REST, GraphQL, WebSocket)
- Authentication and authorization
- Rate limiting and policies
- Developer portal
- Integration with Azure Functions, Logic Apps

**Best Practices:**
- Use API Gateway for public APIs
- Implement authentication and authorization
- Set appropriate rate limits
- Enable caching for static responses
- Monitor API usage and errors
- Version APIs appropriately

---

## Cold Starts

### Mitigation Strategies

**What are Cold Starts?**
- First invocation latency
- Container initialization
- Runtime initialization
- Package loading
- External connection setup

**Cold Start Factors:**
- **Runtime:** Compiled languages (Go, Rust) faster than interpreted (Python, Node.js)
- **Package Size:** Larger packages = longer cold starts
- **Memory:** Higher memory = faster CPU = faster cold starts
- **VPC:** VPC functions have longer cold starts
- **Initialization Code:** Heavy initialization increases cold starts

**Mitigation Strategies:**

1. **Provisioned Concurrency:**
   - Pre-warmed functions
   - Eliminates cold starts for provisioned capacity
   - Costs more but guarantees performance
   - Use for critical paths

2. **Keep Functions Warm:**
   - Scheduled pings (CloudWatch Events)
   - Reserved concurrency
   - Trade-off: Costs money to keep warm

3. **Optimize Package Size:**
   - Minimize dependencies
   - Use layers for shared code
   - Tree-shaking for JavaScript
   - Remove unused code

4. **Use Faster Runtimes:**
   - Compiled languages (Go, Rust)
   - Consider language trade-offs

5. **Optimize Initialization:**
   - Lazy load dependencies
   - Initialize outside handler when possible
   - Connection pooling for databases
   - Cache initialization results

6. **Avoid VPC When Possible:**
   - VPC adds cold start latency
   - Use VPC endpoints if needed
   - Consider VPC connector (GCP) vs VPC (AWS)

---

## Serverless Databases

### DynamoDB, Firestore, Scaling Models, Pricing

**AWS DynamoDB:**
- Fully managed NoSQL database
- Serverless scaling
- On-demand or provisioned capacity
- Global tables for multi-region
- Streams for real-time processing
- TTL for automatic expiration
- Pricing: On-demand or provisioned (read/write capacity units)
- Use cases: High-traffic apps, gaming, IoT

**GCP Firestore:**
- Fully managed NoSQL document database
- Serverless scaling
- Real-time updates
- Offline support (mobile SDKs)
- Automatic multi-region replication
- Pricing: Operations, storage, network
- Use cases: Mobile apps, web apps, real-time apps

**Azure Cosmos DB:**
- Globally distributed database
- Multiple API options (SQL, MongoDB, Cassandra, etc.)
- Serverless capacity mode
- Autoscale provisioned throughput
- Multi-region replication
- Pricing: Request units (RUs), storage
- Use cases: Global apps, multi-model databases

**Serverless Database Benefits:**
- No server management
- Automatic scaling
- Pay per use
- High availability
- Global distribution

**Scaling Models:**
- **On-Demand:** Automatic scaling, pay per request
- **Provisioned:** Set capacity, more predictable costs
- **Autoscale:** Automatic scaling within limits

---

## Use Cases

### Image Processing, Data Pipelines, Async Jobs

**Image Processing:**
- S3 upload → Lambda → Resize/Transform → S3
- Triggered by object creation
- Parallel processing
- Use cases: Thumbnails, format conversion, optimization

**Data Pipelines:**
- Event-driven ETL
- Multiple functions chained
- Step Functions for orchestration
- Use cases: Data transformation, analytics, aggregation

**Async Jobs:**
- Queue-based processing
- Decouple components
- Retry mechanisms
- Use cases: Email sending, notifications, background tasks

**Webhooks:**
- Receive external events
- Process and respond
- API Gateway + Lambda
- Use cases: Third-party integrations, event processing

**API Backends:**
- RESTful APIs
- Serverless functions
- API Gateway
- Use cases: Mobile backends, microservices, serverless websites

**Real-Time Processing:**
- Stream processing
- Event-driven updates
- Use cases: Real-time analytics, dashboards, notifications

---

## Serverless Best Practices

1. **Stateless Functions:**
   - No local state
   - Use external storage (databases, cache)
   - Idempotent operations

2. **Handle Errors:**
   - Retry logic
   - Dead letter queues
   - Error notifications
   - Logging

3. **Optimize Cold Starts:**
   - Provisioned concurrency for critical paths
   - Optimize package size
   - Use faster runtimes when possible

4. **Monitor and Debug:**
   - CloudWatch / Cloud Monitoring
   - X-Ray / Cloud Trace for distributed tracing
   - Log aggregation
   - Error tracking

5. **Security:**
   - Least privilege IAM roles
   - Secrets management
   - VPC for private resources
   - Input validation

6. **Cost Optimization:**
   - Right-size memory allocation
   - Optimize execution time
   - Use appropriate concurrency settings
   - Monitor costs

7. **Testing:**
   - Unit tests
   - Integration tests
   - Local testing (SAM, Functions Framework)
   - Load testing
