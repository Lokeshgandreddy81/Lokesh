# Cloud Compute Services

## Compute Overview

Cloud compute services provide the processing power needed to run applications and workloads. Understanding different compute options helps optimize performance, cost, and scalability.

---

## Virtual Machines (VMs)

### AWS EC2, GCP Compute Engine, Azure VM

**Key Concepts:**
- Virtualized compute resources in the cloud
- Full control over OS and runtime environment
- Various instance types for different workloads

**EC2 (Elastic Compute Cloud) - AWS:**
- Instance types: General purpose, compute-optimized, memory-optimized, storage-optimized, accelerated computing
- AMIs (Amazon Machine Images) for OS templates
- Auto Scaling Groups for dynamic scaling
- Elastic IPs for static IP addresses
- Instance store vs EBS volumes

**Compute Engine - GCP:**
- Machine types: Standard, high-memory, high-CPU, shared-core
- Custom machine types for specific requirements
- Preemptible instances (up to 80% discount)
- Sustained use discounts
- Managed instance groups

**Azure Virtual Machines:**
- VM sizes: General purpose, compute-optimized, memory-optimized, storage-optimized, GPU
- Availability sets and availability zones
- Azure Reserved VM Instances
- Hybrid benefit (bring Windows Server/SQL licenses)

**Sizing Considerations:**
- CPU: vCPUs, processor types (Intel, AMD, ARM)
- Memory: RAM requirements
- Storage: Root volume size, attached storage
- Network: Network performance (low, moderate, high, 10Gbps, 25Gbps)
- Pricing: On-demand, reserved, spot

---

## Containers on Cloud

### ECS, GKE, AKS, Managed Kubernetes, Fargate

**ECS (Elastic Container Service) - AWS:**
- Managed container orchestration
- Supports Docker containers
- EC2 launch type (manage EC2 instances)
- Fargate launch type (serverless containers)
- Task definitions and services
- Integration with ALB/NLB

**GKE (Google Kubernetes Engine) - GCP:**
- Managed Kubernetes service
- Kubernetes-native platform
- Auto-pilot mode (fully managed)
- Standard mode (more control)
- Node pools for different workloads
- Workload identity for secure access

**AKS (Azure Kubernetes Service):**
- Managed Kubernetes orchestration
- Integrated with Azure Active Directory
- Virtual nodes for serverless pods
- Azure Monitor integration
- Azure Container Registry

**Fargate (AWS) / Cloud Run (GCP) / Container Instances (Azure):**
- Serverless container execution
- No server management
- Pay per use
- Automatic scaling
- Ideal for: Microservices, batch jobs, API backends

**Container Orchestration Benefits:**
- Automated deployment and scaling
- Self-healing capabilities
- Service discovery and load balancing
- Rolling updates and rollbacks
- Resource management

---

## Serverless Compute

### AWS Lambda, GCP Cloud Functions, Azure Functions

**Lambda (AWS):**
- Event-driven compute service
- Supports multiple languages (Node.js, Python, Java, Go, .NET, Ruby)
- Execution limits: 15 minutes timeout, 10GB memory, 10GB ephemeral storage
- Cold starts and provisioned concurrency
- Pricing: Pay per request and compute time
- Integration with 200+ AWS services

**Cloud Functions (GCP):**
- Event-driven functions
- Supports Node.js, Python, Go, Java, .NET
- HTTP functions and background functions
- Execution limits: 540 seconds timeout, 8GB memory
- Gen 2 functions (Cloud Run underneath)
- Pricing: Pay per invocation and compute time

**Azure Functions:**
- Serverless compute service
- Supports multiple languages (.NET, Node.js, Python, Java, PowerShell)
- Consumption plan vs Premium plan vs Dedicated plan
- Execution limits: 10 minutes (consumption), unlimited (premium)
- Durable Functions for stateful workflows

**Cold Start Issues:**
- First invocation latency
- Language runtime initialization
- Mitigation strategies:
  - Provisioned concurrency
  - Keep functions warm (scheduled pings)
  - Optimize package size
  - Use faster runtimes
  - Connection pooling for external resources

**Limits:**
- Execution timeout
- Memory allocation
- Concurrent executions
- Request/response payload size
- Temporary storage limits

**Concurrency Controls:**
- Reserved concurrency (guaranteed)
- Provisioned concurrency (pre-warmed)
- Burst concurrency limits
- Per-function concurrency limits

---

## Batch Processing

### AWS Batch, GCP Dataflow, Azure Batch

**AWS Batch:**
- Managed batch computing service
- Automatically provisions compute resources
- Supports Docker containers
- Job queues, compute environments, job definitions
- Integration with Spot Instances for cost savings

**GCP Dataflow:**
- Managed stream and batch processing
- Apache Beam-based
- Auto-scaling
- Unified programming model
- Integration with BigQuery, Pub/Sub, Cloud Storage

**Azure Batch:**
- Cloud-scale job scheduling and compute management
- Large-scale parallel and high-performance computing
- Automatic scaling
- Support for Windows and Linux VMs
- Integration with Azure Active Directory

---

## GPU/TPU Compute for AI/ML

### Inference vs Training

**GPU Compute:**
- AWS: P3, P4, G4, G5 instances
- GCP: A2, T4, P4 instances
- Azure: NC, ND, NV series
- Use cases: Deep learning training, inference, HPC

**TPU (Tensor Processing Unit) - GCP:**
- Custom ASICs designed for ML workloads
- TensorFlow-optimized
- TPU v2, v3, v4, v5
- Ideal for large-scale training

**Inference:**
- Real-time prediction serving
- Lower latency requirements
- Optimize for throughput
- Options: Managed endpoints (SageMaker, Vertex AI), containers on GPU instances

**Training:**
- Model training on large datasets
- Longer-running jobs
- Distributed training support
- Options: GPU/TPU instances, managed training services

---

## Edge Computing

### Cloudflare Workers, Lambda@Edge, GCP Edge TPU

**Edge Computing Concepts:**
- Process data closer to users/devices
- Reduce latency
- Reduce bandwidth costs
- Offload central cloud resources

**Cloudflare Workers:**
- Serverless execution at the edge
- JavaScript/WASM runtime
- Deploy globally to 200+ cities
- KV storage and Durable Objects
- Use cases: API routing, A/B testing, security

**Lambda@Edge:**
- Run Lambda functions at CloudFront edge locations
- Modify requests/responses
- Use cases: Custom authentication, header manipulation, A/B testing
- Limitations: Node.js and Python, smaller package sizes

**GCP Edge TPU:**
- AI inference at the edge
- Low power consumption
- Coral devices (USB, PCIe, SoM)
- Use cases: IoT, smart cameras, embedded ML

---

## Auto-Scaling Strategies

### Metrics-Based Scaling

**Horizontal Scaling (Scale Out):**
- Add/remove instances
- Most common for cloud-native apps
- Distributed workloads
- Better fault tolerance

**Vertical Scaling (Scale Up):**
- Increase instance size
- Limited by instance type max
- Requires downtime (usually)
- Simpler but less flexible

**Metrics-Based Scaling:**
- CPU utilization
- Memory utilization
- Request rate (RPS)
- Network I/O
- Custom metrics
- Queue depth (for message queues)

**Predictive Scaling:**
- Machine learning-based forecasting
- Proactive scaling before demand spikes
- Historical pattern analysis
- AWS Predictive Scaling, GCP Predictive Autoscaling

**Scaling Policies:**
- Target tracking: Maintain target metric value
- Step scaling: Scale based on metric breaches
- Simple scaling: Single step adjustment
- Scheduled scaling: Time-based scaling

**Best Practices:**
- Set appropriate min/max limits
- Use cooldown periods to prevent thrashing
- Monitor scaling events
- Test under load
- Consider cost implications
- Balance between availability and cost
