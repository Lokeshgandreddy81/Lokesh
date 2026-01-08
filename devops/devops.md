# DEVOPS – Automate & Ship Like a Pro

Complete Guide to DevOps Practices, Tools, and Culture

---

## 1. CI/CD (Continuous Integration & Continuous Delivery/Deployment)

### CI Basics

**Core Concepts:**
- Automated builds triggered by code changes
- Run tests automatically on every commit
- Catch issues early in development cycle

**Key Components:**
- **Automated Builds**: Compile code, run build scripts
- **Unit Testing**: Test individual components
- **Integration Testing**: Test component interactions
- **Linting**: Code quality checks
- **Code Coverage**: Measure test coverage

### CD Pipelines

**Pipeline Stages:**
```
Build → Test → Package → Deploy → Rollback Strategies
```

**Continuous Delivery vs Continuous Deployment:**
- **Continuous Delivery**: Deploy-ready code, manual approval for production
- **Continuous Deployment**: Automatic deployment to production after tests pass

### Popular Tools

#### Jenkins
- Open-source automation server
- Plugin ecosystem
- Pipeline as Code (Jenkinsfile)
- Self-hosted option

#### GitHub Actions
- Native CI/CD in GitHub
- YAML-based workflows
- Free for public repos
- Marketplace for actions

#### GitLab CI
- Integrated with GitLab
- `.gitlab-ci.yml` configuration
- Built-in container registry
- Runner system

#### CircleCI
- Cloud-based CI/CD
- Fast parallel builds
- Docker support
- Free tier available

#### Argo Workflows
- Kubernetes-native workflow engine
- DAG-based pipelines
- Integrates with Argo CD
- Cloud-native approach

### Deployment Strategies

#### Rolling Deployment
- Gradually replace old instances with new ones
- Zero downtime
- Rollback by keeping old version

#### Blue/Green Deployment
- Two identical environments (blue = current, green = new)
- Switch traffic all at once
- Fast rollback

#### Canary Deployment
- Deploy new version to small subset of users
- Monitor metrics
- Gradually increase traffic if successful

#### A/B Testing
- Test different versions with different user groups
- Compare metrics
- Statistical significance testing

### Feature Flags & Progressive Delivery

**Tools:**
- **LaunchDarkly**: Feature flag management platform
- **Flagger**: Kubernetes operator for progressive delivery

**Benefits:**
- Release features gradually
- Enable/disable features without deployment
- Test features with subset of users
- Quick rollback

### Pipeline Optimizations

#### Parallelism
- Run independent tasks in parallel
- Reduce total pipeline time
- Matrix builds for multiple configurations

#### Caching
- Cache dependencies (npm, pip packages)
- Cache Docker layers
- Speed up builds

#### Artifacts
- Store build outputs
- Pass artifacts between stages
- Archive for later use

#### Matrix Builds
- Test against multiple versions
- Example: Test Python 3.8, 3.9, 3.10

### Security in Pipelines

#### Code Scanning
- SAST (Static Application Security Testing)
- Dependency vulnerability scanning
- Secret detection

#### SAST/DAST
- **SAST**: Analyze source code for vulnerabilities
- **DAST**: Test running application for vulnerabilities

#### Dependency Scanning
- Check for known vulnerabilities in dependencies
- Automate updates
- License compliance

### Observability in Pipelines

**Pipeline Metrics:**
- Success rate
- Build duration
- MTTR (Mean Time To Recovery)
- Failure frequency

---

## 2. Containers & Orchestration

### Docker Basics

**Core Concepts:**
- Containerization: Package application with dependencies
- Isolation: Each container runs independently
- Portability: Run anywhere Docker is installed

#### Images
- Read-only templates for containers
- Built from Dockerfiles
- Stored in registries (Docker Hub, ECR, GCR)

#### Layers
- Docker images are layered
- Each instruction creates a layer
- Layers are cached and reused
- Optimize by ordering instructions

#### Registries
- Store and distribute images
- Public: Docker Hub
- Private: AWS ECR, Google GCR, Azure ACR

#### Dockerfiles Best Practices
```dockerfile
# Use specific base images
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Use non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:8000/health || exit 1

# Start command
CMD ["python", "app.py"]
```

### Container Lifecycle & Runtime Isolation

#### Namespaces
- Process isolation
- Network isolation
- Filesystem isolation
- User ID isolation

#### cgroups (Control Groups)
- Resource limits (CPU, memory)
- Process groups management
- Resource accounting

### Container Networking

#### Bridge Network
- Default Docker network
- Containers on same bridge can communicate
- Isolated from host

#### Host Network
- Container shares host network
- No isolation
- Better performance

#### Overlay Network
- Multi-host networking
- Docker Swarm, Kubernetes
- Connect containers across hosts

#### Service Discovery
- DNS-based discovery
- Service names as DNS names
- Automatic resolution

### Orchestration: Kubernetes (k8s)

#### Pods
- Smallest deployable unit
- One or more containers
- Shared network and storage

#### Deployments
- Manage replica sets
- Rolling updates
- Rollback capabilities
- Declarative configuration

#### Services
- Expose pods to network
- Load balancing
- Service discovery
- Types: ClusterIP, NodePort, LoadBalancer, ExternalName

#### StatefulSets vs Deployments vs DaemonSets

**Deployments:**
- Stateless applications
- Arbitrary pod names
- Rolling updates

**StatefulSets:**
- Stateful applications
- Ordered, unique pod names
- Stable network identities
- Persistent storage

**DaemonSets:**
- Run one pod per node
- System daemons (logging, monitoring)
- Node-level services

#### ConfigMaps
- Store configuration data
- Decouple config from code
- Mount as files or env vars

#### Secrets
- Store sensitive data (passwords, tokens)
- Base64 encoded (not encrypted by default)
- Use external secret management in production

#### RBAC (Role-Based Access Control)
- Control access to Kubernetes resources
- Roles and RoleBindings
- ServiceAccounts for pods

### Kubernetes Scaling

#### HPA (Horizontal Pod Autoscaler)
- Scale pods based on metrics (CPU, memory)
- Automatic scaling up/down
- Configure min/max replicas

#### VPA (Vertical Pod Autoscaler)
- Adjust resource requests/limits
- Right-size containers
- Reduce resource waste

#### Cluster Autoscaler
- Scale nodes based on demand
- Add/remove nodes automatically
- Cloud provider integration

### Service Mesh

#### Istio
- Traffic management
- Security (mTLS)
- Observability
- Policy enforcement

#### Linkerd
- Lightweight service mesh
- Simpler than Istio
- Performance focused

**Features:**
- Traffic routing
- Load balancing
- Circuit breaking
- Observability
- Zero-trust security

### Advanced Container Tech

#### containerd
- Industry-standard container runtime
- Used by Docker and Kubernetes
- Low-level runtime interface

#### CRI-O
- Kubernetes-native container runtime
- OCI-compliant
- Lightweight

#### OCI Images
- Open Container Initiative
- Standard image format
- Interoperability

#### Sandboxed Runtimes

**gVisor:**
- Application kernel in userspace
- Strong isolation
- Slower but more secure

**Kata Containers:**
- Lightweight VMs as containers
- Hardware-level isolation
- VM security with container speed

---

## 3. Infrastructure as Code (IaC)

### Why IaC

**Benefits:**
- **Consistency**: Same infrastructure every time
- **Versioning**: Track infrastructure changes
- **Reproducibility**: Recreate environments easily
- **Collaboration**: Code review for infrastructure
- **Documentation**: Code serves as documentation

### Tools

#### Terraform
- Declarative infrastructure provisioning
- Multi-cloud support
- State management
- Module system

#### Pulumi
- Code in real programming languages
- Type safety
- Testing support

#### Ansible
- Agentless configuration management
- YAML-based playbooks
- Idempotent operations

#### Chef
- Configuration management
- Ruby-based DSL
- Agent-based

#### Puppet
- Declarative configuration management
- Puppet DSL
- Agent-based

#### AWS CloudFormation
- AWS-native IaC
- JSON/YAML templates
- Stack management

### Terraform Deep Dive

#### Modules
- Reusable infrastructure components
- Parameterize for different environments
- Module registry

#### State Management
- Tracks current infrastructure state
- Backend configuration (S3, etc.)
- State locking (DynamoDB)
- Remote state

#### Workspaces
- Multiple environments
- Separate state per workspace
- Switch between environments

#### Providers
- Cloud provider plugins
- AWS, GCP, Azure, Kubernetes, etc.
- Configure credentials

#### Idempotency & Immutability
- **Idempotency**: Run multiple times, same result
- **Immutability**: Replace instead of modify
- Prevents configuration drift

### GitOps Practices

#### ArgoCD
- Declarative GitOps tool
- Syncs Kubernetes from Git
- Continuous reconciliation
- Web UI

#### FluxCD
- GitOps operator for Kubernetes
- Automatically syncs from Git
- Helm support

**GitOps Principles:**
- Git as source of truth
- Declarative configuration
- Automated synchronization
- Continuous reconciliation

### Policy as Code

#### OPA (Open Policy Agent)
- Declarative policy language (Rego)
- Policy enforcement
- Kubernetes admission control

#### HashiCorp Sentinel
- Policy as code for HashiCorp products
- Terraform policy enforcement
- Prevent bad infrastructure

### Secret Management in IaC

#### Vault
- Centralized secret management
- Dynamic secrets
- Encryption as a service

#### SSM Parameter Store
- AWS parameter storage
- Encrypted parameters
- Versioning

#### Sealed Secrets
- Kubernetes secret encryption
- Git-friendly (encrypted YAML)
- Decrypt in cluster

### Testing Infrastructure

#### terratest
- Test Terraform code
- Write tests in Go
- Validate infrastructure

#### kitchenCI
- Test infrastructure with Test Kitchen
- Multiple test frameworks
- Multi-cloud testing

#### Policy Validation
- Validate before deploy
- Prevent misconfigurations
- Cost estimation

---

## 4. Monitoring, Logging & Observability

### The 3 Pillars

#### Metrics
- Numerical measurements over time
- Aggregated data
- Examples: CPU usage, request rate, error rate

#### Logs
- Event records
- Structured or unstructured
- Examples: Application logs, access logs

#### Traces
- Request journey through system
- Distributed tracing
- Examples: Request flow across services

### Monitoring Tools

#### Prometheus
- Time-series database
- Pull-based metrics
- PromQL query language
- Alertmanager for alerts

#### Grafana
- Visualization and dashboards
- Connect to multiple data sources
- Beautiful graphs and charts

#### CloudWatch
- AWS monitoring service
- Metrics, logs, alarms
- Integrated with AWS services

#### Datadog
- SaaS monitoring platform
- APM, logs, metrics
- Infrastructure monitoring

#### New Relic
- Application performance monitoring
- Full-stack observability
- Real-time insights

### Centralized Logging

#### ELK Stack (Elasticsearch, Logstash, Kibana)
- **Elasticsearch**: Search and analytics engine
- **Logstash**: Log processing pipeline
- **Kibana**: Visualization and dashboards

#### Fluentd
- Unified logging layer
- Collect, process, route logs
- Pluggable architecture

#### Loki
- Log aggregation system
- Label-based indexing
- Grafana integration

### Distributed Tracing

#### Jaeger
- Distributed tracing system
- OpenTelemetry compatible
- Service dependency graphs

#### Zipkin
- Distributed tracing
- Request flow visualization
- Performance analysis

#### OpenTelemetry
- Observability framework
- Vendor-neutral
- Metrics, logs, traces

### Alerting & Incident Response

#### PagerDuty
- Incident management
- On-call scheduling
- Escalation policies

#### OpsGenie
- Alert routing and on-call
- Integration with monitoring tools
- Incident response

#### Alertmanager
- Prometheus alerting
- Grouping and routing
- Silence and inhibition

### SLOs, SLIs, Error Budgets

**SLO (Service Level Objective):**
- Target for service reliability
- Example: 99.9% uptime

**SLI (Service Level Indicator):**
- Measured reliability
- Example: Actual uptime percentage

**Error Budget:**
- Acceptable unreliability
- Budget = 100% - SLO
- Used for release decisions

### Chaos Engineering

#### Gremlin
- Chaos engineering platform
- Controlled experiments
- Resilience testing

#### Chaos Monkey
- Netflix's chaos tool
- Randomly terminates instances
- Test fault tolerance

#### Litmus Chaos
- Kubernetes chaos engineering
- Pod failures, network chaos
- Validate resilience

### Auto-Remediation

**Self-Healing Workflows:**
- Automatically fix common issues
- Ansible/Terraform + Lambda
- Reduce manual intervention
- Examples: Restart failed pods, scale up on high load

---

## 5. DevSecOps & Security

### Shift-Left Security

**Core Concept:**
- Integrate security early in development
- Not just in production
- Security checks in CI/CD

### Secrets Management

#### Vault
- Centralized secret management
- Dynamic secrets
- Encryption as a service

#### KMS (Key Management Service)
- Cloud key management
- AWS KMS, Google Cloud KMS
- Encryption key lifecycle

#### SSM Parameter Store
- AWS parameter storage
- Encrypted parameters
- Versioning and access control

#### Sealed Secrets in Kubernetes
- Encrypt secrets for Git storage
- Decrypt in cluster
- GitOps-friendly

### Container Security

#### Image Scanning
- **Trivy**: Vulnerability scanner
- **Clair**: Container vulnerability scanner
- Scan for known CVEs
- CI/CD integration

#### Runtime Protection
- **Falco**: Runtime security monitoring
- **Sysdig**: Container security platform
- Detect anomalous behavior
- Policy enforcement

### Supply Chain Security

#### SBOMs (Software Bill of Materials)
- List of dependencies
- Track vulnerabilities
- Compliance requirements

#### Image Signing
- **cosign**: Container image signing
- **Notary**: Content trust
- Verify image integrity
- Prevent tampering

#### Provenance (SLSA Framework)
- Supply-chain Levels for Software Artifacts
- Build provenance
- Verify build process
- Security levels

### Zero Trust Principles

**Core Principles:**
- Never trust, always verify
- Least privilege access
- Assume breach
- Verify explicitly

**In Pipelines & Infrastructure:**
- Mutual TLS (mTLS)
- Role-based access
- Network segmentation
- Continuous verification

### IAM Best Practices for DevOps

- **Least Privilege**: Minimum necessary permissions
- **Temporary Credentials**: Rotate frequently
- **Service Accounts**: Non-human accounts
- **Audit Logging**: Track all access
- **Multi-Factor Authentication**: Additional security layer

### Security Testing Automation

#### SAST (Static Application Security Testing)
- Analyze source code
- Find vulnerabilities early
- Integrate in CI/CD

#### DAST (Dynamic Application Security Testing)
- Test running application
- Runtime vulnerability detection
- Black-box testing

#### Dependency Vulnerability Scanning
- Check dependencies for CVEs
- Automate updates
- License compliance

---

## 6. DevOps Culture & Practices

### Agile vs DevOps vs SRE

**Agile:**
- Software development methodology
- Iterative development
- Customer collaboration

**DevOps:**
- Culture and practices
- Collaboration between Dev and Ops
- Automation and tooling

**SRE (Site Reliability Engineering):**
- Google's approach to operations
- Software engineering applied to operations
- Balance reliability and feature velocity

**Differences & Overlaps:**
- Agile focuses on development process
- DevOps bridges development and operations
- SRE applies engineering to operations
- All emphasize automation and collaboration

### CI/CD Maturity Models

**Level 1: Manual**
- Manual builds and deployments
- No automation

**Level 2: Basic Automation**
- Automated builds
- Manual deployments

**Level 3: Continuous Integration**
- Automated builds and tests
- Regular commits trigger builds

**Level 4: Continuous Delivery**
- Automated deployment to staging
- Manual approval for production

**Level 5: Continuous Deployment**
- Fully automated pipeline
- Automatic production deployment

### DORA Metrics

**Deployment Frequency:**
- How often deployments occur
- More frequent = better

**Lead Time:**
- Time from commit to production
- Shorter = better

**MTTR (Mean Time To Recovery):**
- Time to recover from failures
- Shorter = better

**Change Failure Rate:**
- Percentage of changes causing failures
- Lower = better

### Blameless Postmortems

**Principles:**
- Focus on process, not people
- Learn from incidents
- Prevent recurrence
- Share knowledge

**Structure:**
- Timeline of events
- Root cause analysis
- Impact assessment
- Action items

### ChatOps

**Concept:**
- Integrate operations into chat tools
- Slack/Teams bots
- Execute commands from chat
- Collaboration and visibility

**Benefits:**
- Centralized operations
- Team visibility
- Audit trail
- Easy access

### Site Reliability Engineering (SRE)

#### SLIs/SLOs
- **SLI**: Measured reliability metric
- **SLO**: Target for reliability
- Define what "reliable" means

#### Error Budgets
- Acceptable unreliability
- Used for release decisions
- Balance reliability and velocity

#### Toil Reduction
- Automate repetitive tasks
- Focus on engineering work
- Reduce manual operations

### Cost Optimization Culture

#### FinOps
- Financial operations for cloud
- Cost accountability
- Cloud cost governance

#### Practices:
- Right-sizing resources
- Spot/Preemptible instances
- Auto-scaling policies
- Cost allocation tags
- Regular cost reviews

---

## 7. Capstone DevOps Projects

### Project 1: Full CI/CD Pipeline
- Build CI/CD pipeline with GitHub Actions
- Deploy to AWS/GCP
- Automated testing
- Deployment strategies

### Project 2: Container Orchestration
- Containerize monolithic app
- Orchestrate on Kubernetes
- Add auto-scaling (HPA)
- Service mesh (Istio/Linkerd)

### Project 3: GitOps Implementation
- Implement GitOps with ArgoCD
- Deploy microservices
- Progressive delivery
- Automated sync

### Project 4: Observability Stack
- Prometheus + Grafana
- Loki for logging
- Jaeger for tracing
- Full telemetry setup

### Project 5: Chaos Engineering
- Inject pod failures
- Validate failover
- Test recovery
- Resilience validation

### Project 6: Secure Pipeline
- Implement SAST
- Container scanning (Trivy)
- Secret scanning
- Security gates in CI/CD

---

## 8. Extra Topics (for Mastery)

### Infra Cost Awareness
- Spot instances
- Autoscaling policies
- Right-sizing
- Cost monitoring

### Multi-Cloud DevOps Pipelines
- CI/CD across AWS + GCP
- Cloud-agnostic tools
- Multi-cloud strategies

### Edge DevOps
- Deploy to edge locations
- Cloudflare Workers
- K3s (lightweight Kubernetes)
- IoT deployments

### AI in DevOps
- AIOps for anomaly detection
- Predictive scaling
- Intelligent alerting
- Automation with AI

### Policy Enforcement Pipelines
- OPA/Gatekeeper for Kubernetes
- Policy as code
- Automated compliance
- Governance

---

# DevOps Checklist

## CI/CD
- [ ] Automated builds
- [ ] Automated testing
- [ ] Deployment automation
- [ ] Rollback strategies
- [ ] Feature flags

## Containers
- [ ] Docker basics
- [ ] Dockerfile best practices
- [ ] Container registry
- [ ] Kubernetes fundamentals

## Infrastructure as Code
- [ ] Terraform basics
- [ ] State management
- [ ] Modules
- [ ] GitOps setup

## Monitoring
- [ ] Metrics collection
- [ ] Log aggregation
- [ ] Distributed tracing
- [ ] Alerting setup

## Security
- [ ] Secrets management
- [ ] Image scanning
- [ ] SAST/DAST
- [ ] Security policies

## Culture
- [ ] Blameless postmortems
- [ ] SLOs defined
- [ ] Cost optimization
- [ ] Documentation

---

*End of DevOps Guide*
