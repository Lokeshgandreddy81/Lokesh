# Cloud Computing Fundamentals

## Cloud Models & Fundamentals

### On-Prem vs Private Cloud vs Public Cloud vs Hybrid vs Multi-Cloud

**On-Premises (On-Prem)**
- Infrastructure hosted and managed on-site
- Full control but requires capital investment
- Higher maintenance and operational overhead

**Private Cloud**
- Cloud infrastructure dedicated to a single organization
- Can be on-premises or hosted by third party
- Enhanced security and control
- Ideal for compliance and regulatory requirements

**Public Cloud**
- Services provided over the public internet
- Shared infrastructure (multi-tenant)
- Pay-as-you-go pricing model
- Examples: AWS, Azure, GCP

**Hybrid Cloud**
- Combination of private and public clouds
- Data and applications can move between environments
- Balances control, security, and scalability
- Examples: AWS Outposts, Azure Arc, Google Anthos

**Multi-Cloud**
- Using services from multiple cloud providers
- Avoids vendor lock-in
- Optimizes for best-of-breed services
- Requires management across platforms

---

### Service Models: IaaS, PaaS, SaaS, FaaS

**IaaS (Infrastructure as a Service)**
- Provides virtualized computing resources over the internet
- User manages: OS, runtime, data, applications
- Provider manages: virtualization, servers, storage, networking
- Examples: AWS EC2, Google Compute Engine, Azure VMs
- Use cases: Full control over infrastructure, custom configurations

**PaaS (Platform as a Service)**
- Provides platform for developing, testing, and deploying applications
- User manages: Applications and data
- Provider manages: Runtime, middleware, OS, virtualization, servers
- Examples: Google App Engine, Heroku, Azure App Service
- Use cases: Application development without infrastructure management

**SaaS (Software as a Service)**
- Delivers software applications over the internet
- User manages: User-specific application settings
- Provider manages: Everything else
- Examples: Gmail, Salesforce, Dropbox, Office 365
- Use cases: Ready-to-use applications, minimal IT overhead

**FaaS (Function as a Service)**
- Serverless computing model
- Execute code in response to events
- User manages: Code and functions
- Provider manages: Everything else including scaling
- Examples: AWS Lambda, Google Cloud Functions, Azure Functions
- Use cases: Event-driven applications, microservices

---

### Shared Responsibility Model

**What Cloud Provider Manages:**
- Physical infrastructure (data centers, servers, networking hardware)
- Virtualization layer
- Physical security
- Network infrastructure
- Storage infrastructure

**What You Manage (Varies by Service Model):**

**IaaS:**
- Operating system
- Runtime and middleware
- Applications and data
- Identity and access management
- Network traffic protection
- Encryption

**PaaS:**
- Applications and data
- Access management
- Application configuration

**SaaS:**
- User access and data usage
- Organizational policies

---

### Cloud Providers: AWS, GCP, Azure

**AWS (Amazon Web Services)**
- Strengths: Largest market share, extensive service catalog, mature ecosystem
- Pricing: Pay-as-you-go, reserved instances, spot instances
- Global Infrastructure: 31 regions, 99 availability zones, 400+ edge locations
- Best for: Enterprise workloads, startups, diverse service needs

**GCP (Google Cloud Platform)**
- Strengths: Strong in data analytics, AI/ML, Kubernetes-native
- Pricing: Sustained use discounts, committed use contracts
- Global Infrastructure: 40+ regions, 120+ zones
- Best for: Data analytics, AI/ML workloads, containerized applications

**Azure (Microsoft Azure)**
- Strengths: Enterprise integration (Active Directory, Office 365), hybrid cloud
- Pricing: Pay-as-you-go, reserved instances, hybrid benefit
- Global Infrastructure: 60+ regions, 200+ datacenters
- Best for: Microsoft-centric organizations, enterprise hybrid scenarios

---

### Elasticity vs Scalability

**Scalability:**
- Ability to handle growing workload by adding resources
- Scale Up (Vertical): Increase capacity of existing resources (more CPU, RAM)
- Scale Out (Horizontal): Add more resources/instances

**Elasticity:**
- Ability to automatically scale resources up or down based on demand
- Dynamic resource allocation
- Pay only for what you use
- Auto-scaling groups and policies

**Auto-Scaling:**
- Metrics-based scaling (CPU, memory, request rate)
- Predictive scaling (machine learning-based)
- Scheduled scaling (time-based)
- Target tracking policies

---

### Cloud Economics Basics

**CapEx vs OpEx:**
- **Capital Expenditure (CapEx):** Upfront investment in physical infrastructure
- **Operational Expenditure (OpEx):** Ongoing costs for services used

**Cloud Pricing Models:**

**On-Demand Instances:**
- Pay for compute capacity per hour/second
- No upfront payment or long-term commitment
- Flexible but higher cost per unit

**Reserved Instances:**
- 1-3 year commitment
- Up to 75% savings compared to on-demand
- Predictable workloads

**Spot Instances:**
- Bid on unused capacity
- Up to 90% savings
- Can be interrupted
- Ideal for fault-tolerant, flexible workloads

**Savings Plans:**
- Flexible pricing model
- Commit to usage amount (measured in $/hour)
- Up to 72% savings
- Applies across instance families, sizes, regions

---

## From Base.pdf: Cloud Computing Essentials

### Core Concepts

**Cloud Models:**
- IaaS (e.g., EC2, Compute Engine)
- PaaS (e.g., App Engine, Heroku)
- SaaS (e.g., Gmail, Office 365)

**Compute:**
- EC2 (AWS), Cloud Run (GCP), App Engine (GCP), VMs

**Storage:**
- S3 (AWS), Cloud Storage (GCP)
- Object vs Block storage
- Public access configurations

**Networking:**
- VPC (Virtual Private Cloud)
- Subnets (public vs private)
- Firewall rules
- Load balancers

**IAM:**
- Roles and policies
- Service accounts
- Access management

**Serverless:**
- Lambda (AWS), GCP Cloud Functions
- Triggers and event sources
- Cold start considerations

**Monitoring & Logging:**
- CloudWatch (AWS)
- Logs Explorer (GCP)
- Alerts and notifications

**App Deployment:**
- CLI vs Console deployment
- Environment variables
- Database connections
