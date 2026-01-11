# Application Deployment

## Deployment Overview

Application deployment in the cloud involves automating the process of building, testing, and deploying applications to cloud environments. Understanding deployment strategies and tools helps ensure reliable, scalable, and efficient deployments.

---

## CI/CD Pipelines in Cloud

### GitHub Actions → Cloud Deploy, CodePipeline, Cloud Build, Azure DevOps

**CI/CD Overview:**
- **CI (Continuous Integration):** Automate building and testing
- **CD (Continuous Delivery/Deployment):** Automate deployment
- Benefits: Faster releases, fewer errors, repeatable processes

**GitHub Actions:**
- CI/CD platform integrated with GitHub
- Workflows defined in YAML
- Build, test, deploy to cloud
- Marketplace for actions
- Integration with AWS, GCP, Azure
- Pricing: Free for public repos, paid for private

**AWS CodePipeline:**
- Fully managed CI/CD service
- Integrates with CodeBuild, CodeDeploy
- Source: GitHub, CodeCommit, S3
- Build: CodeBuild, Jenkins
- Deploy: CodeDeploy, ECS, Lambda, CloudFormation
- Pipeline visualization
- Pricing: Per active pipeline per month

**GCP Cloud Build:**
- Fully managed CI/CD platform
- Build container images, run tests
- Integration with Cloud Source Repositories, GitHub, Bitbucket
- Deploy to Cloud Run, GKE, App Engine
- Build triggers
- Pricing: Per build minute

**Azure DevOps:**
- Full DevOps platform
- Azure Pipelines for CI/CD
- Source: Azure Repos, GitHub, Bitbucket
- Build and release pipelines
- Deployment to Azure services
- Pricing: Free tier available, paid for more parallel jobs

**Pipeline Stages:**
1. **Source:** Code repository (GitHub, GitLab, Bitbucket)
2. **Build:** Compile, test, package
3. **Test:** Automated testing
4. **Deploy:** Deploy to environments
5. **Verify:** Health checks, smoke tests

---

## Deployment Strategies

### Rolling, Blue/Green, Canary, Feature Flags

**Rolling Deployment:**
- Gradually replace old instances with new ones
- Zero downtime (when done correctly)
- Rollback by stopping rollout
- Use cases: Stateless applications, auto-scaling groups
- Risks: Running both versions simultaneously

**Blue/Green Deployment:**
- Deploy new version (green) alongside old (blue)
- Switch traffic all at once
- Instant rollback (switch back to blue)
- Requires duplicate infrastructure
- Use cases: Database migrations, critical applications
- Benefits: Fast rollback, no version mixing

**Canary Deployment:**
- Deploy new version to small percentage of traffic
- Monitor metrics
- Gradually increase traffic if healthy
- Rollback if issues detected
- Use cases: Testing in production, risk reduction
- Benefits: Early issue detection, gradual rollout

**Feature Flags (Feature Toggles):**
- Runtime configuration to enable/disable features
- Control feature rollout
- A/B testing
- Gradual rollout
- Instant disable without deployment
- Tools: LaunchDarkly, AWS AppConfig, Azure App Configuration

**Deployment Strategy Comparison:**

| Strategy | Downtime | Rollback Speed | Infrastructure Cost | Risk |
|----------|----------|----------------|---------------------|------|
| Rolling | None | Slow | Low | Medium |
| Blue/Green | None | Instant | High | Low |
| Canary | None | Fast | Medium | Low |
| Feature Flags | None | Instant | Low | Very Low |

---

## Infrastructure as Code (IaC)

### Terraform, Pulumi, CloudFormation, ARM Templates

**Infrastructure as Code (IaC):**
- Manage infrastructure using code
- Version control infrastructure
- Repeatable and consistent
- Faster provisioning
- Reduced errors

**Terraform:**
- Open-source IaC tool
- Multi-cloud support (AWS, GCP, Azure, etc.)
- Declarative syntax (HCL)
- State management
- Plan and apply workflow
- Modules for reusability
- Providers for cloud services
- Use cases: Multi-cloud, complex infrastructure

**Pulumi:**
- IaC using programming languages (TypeScript, Python, Go, C#)
- Multi-cloud support
- Type safety
- Testing and IDE support
- State management
- Use cases: Programmers comfortable with code

**AWS CloudFormation:**
- AWS-native IaC
- JSON or YAML templates
- Stack management
- Change sets (preview changes)
- Drift detection
- Cross-stack references
- Use cases: AWS-only, AWS-native features

**Azure Resource Manager (ARM) Templates:**
- Azure-native IaC
- JSON templates
- Resource groups
- Template specs for reusability
- Bicep (simplified syntax)
- Use cases: Azure-only, Azure-native features

**GCP Deployment Manager:**
- GCP-native IaC (deprecated in favor of Terraform)
- YAML templates
- Use Terraform or Pulumi for GCP

**IaC Best Practices:**
- Version control all infrastructure code
- Use modules/templates for reusability
- Test infrastructure changes
- Use state locking (Terraform)
- Review changes before applying
- Document infrastructure

---

## GitOps

### ArgoCD, Flux, Declarative Infra Sync from GitHub

**GitOps:**
- Git as single source of truth
- Declarative infrastructure
- Automated synchronization
- Git workflows for infrastructure
- Continuous delivery

**ArgoCD:**
- GitOps continuous delivery tool
- Kubernetes-native
- Syncs Kubernetes manifests from Git
- Web UI and CLI
- Multi-cluster support
- Health monitoring
- Rollback capabilities
- Use cases: Kubernetes deployments, GitOps workflows

**Flux:**
- GitOps toolkit for Kubernetes
- Cloud-native computing foundation project
- Automates deployments
- Multiple Git sources
- Image automation
- Helm and Kustomize support
- Use cases: Kubernetes GitOps, automated deployments

**GitOps Workflow:**
1. Developers push code to Git
2. CI pipeline builds artifacts
3. Update Git repository with new image tags
4. GitOps tool detects changes
5. Automatically syncs to cluster
6. Rollback by reverting Git commits

**Benefits:**
- Git as audit log
- Easy rollback
- Collaboration through Git
- Consistency across environments
- Automated deployments

---

## Secrets & Config Management in Deploys

### SSM Parameter Store, Secrets Manager, Vault

**Secrets Management:**
- Secure storage of sensitive data
- Encryption at rest and in transit
- Access control
- Rotation capabilities
- Audit logging

**AWS Systems Manager Parameter Store:**
- Store configuration and secrets
- Standard (free) and Advanced (paid) tiers
- Encryption with KMS
- Versioning
- Integration with Lambda, ECS, EC2
- Use cases: Application configuration, secrets storage

**AWS Secrets Manager:**
- Managed secrets storage
- Automatic rotation for RDS, Redshift, DocumentDB
- Integration with Lambda for custom rotation
- Encryption with KMS
- Versioning
- Use cases: Database passwords, API keys, credentials

**GCP Secret Manager:**
- Centralized secrets management
- Automatic replication
- Versioning
- IAM integration
- Audit logging
- Use cases: API keys, passwords, certificates

**Azure Key Vault:**
- Secrets, keys, and certificates
- HSM-backed keys
- Access policies and RBAC
- Audit logging
- Integration with Azure services
- Use cases: Secrets, encryption keys, certificates

**HashiCorp Vault:**
- Open-source secrets management
- Dynamic secrets
- Secret engines (AWS, databases, etc.)
- Encryption as a service
- Audit logging
- Self-hosted or cloud (HCP Vault)
- Use cases: Complex secrets management, dynamic secrets

**Best Practices:**
- Never hardcode secrets
- Use secrets manager for all secrets
- Enable automatic rotation when possible
- Use least privilege access
- Audit secret access
- Use environment variables or configuration files

---

## Multi-Region & Hybrid Deployments

### Latency-Based Routing, Failover Drills

**Multi-Region Deployment:**
- Deploy to multiple geographic regions
- Benefits:
  - Lower latency (closer to users)
  - High availability (survive region failures)
  - Compliance (data residency)
  - Disaster recovery

**Latency-Based Routing:**
- Route traffic to lowest latency region
- AWS Route 53 latency-based routing
- GCP Cloud Load Balancing (global)
- Azure Traffic Manager (performance routing)
- Use cases: Global applications, user experience optimization

**Failover Routing:**
- Automatic failover to backup region
- Health checks determine active region
- Route 53 failover routing
- Cloud Load Balancing failover
- Use cases: High availability, disaster recovery

**Failover Drills:**
- Test failover procedures
- Verify data replication
- Test health checks
- Verify DNS routing
- Document procedures
- Regular drills (quarterly or annually)

**Hybrid Deployments:**
- On-premises + cloud
- Data synchronization
- Identity federation
- Network connectivity (VPN, Direct Connect)
- Use cases: Migration, compliance, data sovereignty

**Best Practices:**
- Replicate data across regions
- Test failover regularly
- Monitor all regions
- Document procedures
- Plan for data consistency
- Consider data residency requirements

---

## Container Orchestration

### EKS, GKE, AKS, Deployments, Scaling, Upgrades

**Kubernetes Orchestration:**

**EKS (Elastic Kubernetes Service - AWS):**
- Managed Kubernetes service
- EC2 or Fargate node groups
- IAM integration (IRSA)
- VPC integration
- Auto-scaling
- Use cases: Kubernetes workloads on AWS

**GKE (Google Kubernetes Engine - GCP):**
- Managed Kubernetes service
- Standard or Autopilot mode
- Workload Identity
- VPC-native networking
- Auto-scaling
- Use cases: Kubernetes workloads on GCP

**AKS (Azure Kubernetes Service):**
- Managed Kubernetes service
- Virtual nodes (serverless)
- Azure AD integration
- Virtual network integration
- Auto-scaling
- Use cases: Kubernetes workloads on Azure

**Deployments:**
- Declarative updates for Pods and ReplicaSets
- Rolling updates and rollbacks
- Health checks
- Scaling
- Use cases: Stateless applications

**Scaling:**
- **Manual Scaling:** kubectl scale
- **Horizontal Pod Autoscaler (HPA):** Scale based on CPU/memory
- **Vertical Pod Autoscaler (VPA):** Adjust resource requests
- **Cluster Autoscaler:** Add/remove nodes
- **Custom Metrics:** Scale based on custom metrics

**Upgrades:**
- Rolling upgrades
- Blue/green deployments
- Canary deployments
- Cluster upgrades (managed by cloud provider)
- Node upgrades
- Use cases: Zero-downtime updates

---

## Security in Pipelines

### Image Signing, SBOMs, Dependency Scanning

**Image Signing:**
- Sign container images
- Verify image integrity
- Prevent tampering
- Tools: Cosign, Notary, Docker Content Trust
- Integration with registries
- Use cases: Supply chain security, compliance

**SBOM (Software Bill of Materials):**
- List of components in software
- Dependencies and licenses
- Vulnerability tracking
- Formats: SPDX, CycloneDX
- Tools: Syft, Trivy
- Use cases: Security audits, compliance, vulnerability management

**Dependency Scanning:**
- Scan dependencies for vulnerabilities
- OWASP dependency check
- Snyk, WhiteSource, Mend
- GitHub Dependabot
- CI/CD integration
- Use cases: Early vulnerability detection

**Security Best Practices:**
- Sign all container images
- Scan for vulnerabilities
- Use minimal base images
- Keep dependencies updated
- Use dependency scanning in CI/CD
- Generate SBOMs
- Implement security policies

---

## Cost-Aware Deployments

### Spot Instances, Scale-to-Zero, Right-Sizing Resources

**Spot Instances:**
- Use unused capacity at discount (up to 90%)
- Can be interrupted
- Use cases: Fault-tolerant workloads, batch processing, dev/test
- Best practices:
  - Use for stateless workloads
  - Implement checkpointing
  - Use spot fleets for availability
  - Monitor spot prices

**Scale-to-Zero:**
- Scale down to zero when not in use
- Serverless (Lambda, Cloud Functions, Cloud Run)
- Pay only when running
- Use cases: Intermittent workloads, APIs with variable traffic

**Right-Sizing Resources:**
- Match resource allocation to actual needs
- Monitor resource utilization
- Use recommendations from cloud providers
- Benefits:
  - Cost savings
  - Better performance
  - Efficiency

**Cost Optimization Strategies:**
- Use spot instances for appropriate workloads
- Scale to zero when possible
- Right-size instances
- Use reserved instances for steady workloads
- Monitor and optimize costs
- Use cost allocation tags
- Regular cost reviews

---

## Deployment Best Practices

1. **Automate Everything:**
   - CI/CD pipelines
   - Infrastructure as code
   - Automated testing
   - Automated deployments

2. **Use Deployment Strategies:**
   - Choose appropriate strategy (rolling, blue/green, canary)
   - Test in staging
   - Monitor during deployment
   - Have rollback plan

3. **Security:**
   - Scan images for vulnerabilities
   - Sign container images
   - Manage secrets properly
   - Use least privilege

4. **Monitoring:**
   - Monitor deployments
   - Set up alerts
   - Track deployment metrics
   - Log deployment events

5. **Documentation:**
   - Document deployment procedures
   - Document rollback procedures
   - Document configuration
   - Keep runbooks updated

6. **Testing:**
   - Test in staging
   - Smoke tests after deployment
   - Load testing
   - Security testing

7. **Cost Optimization:**
   - Right-size resources
   - Use spot instances appropriately
   - Scale to zero when possible
   - Monitor costs
