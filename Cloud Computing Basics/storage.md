# Cloud Storage Services

## Storage Overview

Cloud storage services provide scalable, durable, and cost-effective solutions for storing data. Understanding different storage types helps optimize for performance, cost, and use cases.

---

## Object Storage

### S3, GCS, Azure Blob

**AWS S3 (Simple Storage Service):**
- Unlimited storage capacity
- 99.999999999% (11 9's) durability
- Storage classes: Standard, Intelligent-Tiering, Standard-IA, One Zone-IA, Glacier, Deep Archive
- Versioning and lifecycle policies
- Event notifications (S3 Events → Lambda, SQS, SNS)
- Presigned URLs for temporary access
- Cross-region replication (CRR)
- Encryption at rest (SSE-S3, SSE-KMS, SSE-C)
- Access control: Bucket policies, ACLs, IAM

**Google Cloud Storage (GCS):**
- Storage classes: Standard, Nearline, Coldline, Archive
- Lifecycle management
- Versioning and object versioning
- Cloud CDN integration
- Uniform bucket-level access
- Signed URLs for temporary access
- Transfer service for data migration
- Encryption: Google-managed or customer-managed keys

**Azure Blob Storage:**
- Access tiers: Hot, Cool, Archive
- Blob types: Block blobs, Append blobs, Page blobs
- Lifecycle management policies
- Azure CDN integration
- Shared access signatures (SAS)
- Soft delete and point-in-time restore
- Encryption at rest and in transit

**Key Concepts:**
- **Durability:** Data preservation (measured in 9's)
- **Availability:** Uptime percentage
- **Consistency:** Immediate vs eventual consistency
- **Presigned URLs:** Temporary access without exposing credentials
- **Lifecycle Policies:** Automatic tiering/archival based on age or rules

---

## Block Storage

### EBS, Persistent Disks

**AWS EBS (Elastic Block Store):**
- Volume types:
  - **gp3/gp2:** General purpose SSD
  - **io1/io2:** Provisioned IOPS SSD
  - **st1:** Throughput optimized HDD
  - **sc1:** Cold HDD
- Snapshots for backup
- Encryption at rest
- Multi-attach (io1/io2)
- EBS-optimized instances for better performance
- IOPS and throughput configuration
- Volume resizing (online with some limitations)

**GCP Persistent Disks:**
- Disk types:
  - **pd-standard:** Standard persistent disk
  - **pd-ssd:** SSD persistent disk
  - **pd-balanced:** Balanced performance and cost
  - **pd-extreme:** Highest performance
- Snapshots for backup
- Regional persistent disks (multi-zone)
- Encryption at rest (Google-managed or customer-managed)
- Performance: IOPS and throughput based on disk type and size
- Resize while attached

**Azure Managed Disks:**
- Disk types:
  - **Premium SSD:** High-performance SSD
  - **Standard SSD:** Cost-effective SSD
  - **Standard HDD:** Lower cost HDD
  - **Ultra Disk:** Highest performance
- Snapshots and disk images
- Encryption at rest
- Disk bursting for Premium SSD
- Shared disks (Azure shared disks)

**Key Concepts:**
- **IOPS:** Input/Output Operations Per Second
- **Throughput:** Data transfer rate (MB/s)
- **Latency:** Time for I/O operations
- **Snapshots:** Point-in-time backups (incremental)
- **Performance Classes:** Optimized for different workloads

---

## File Storage

### EFS, Filestore, Azure Files

**AWS EFS (Elastic File System):**
- Fully managed NFS file system
- POSIX-compliant
- Multiple availability zones
- Performance modes: General Purpose, Max I/O
- Throughput modes: Bursting, Provisioned
- Access points for application-specific access
- Encryption at rest and in transit
- Lifecycle management (IA storage class)
- Use cases: Shared storage for multiple EC2 instances, content management, web serving

**GCP Filestore:**
- Fully managed file storage
- NFS v3 protocol
- Performance tiers: Basic, High Scale, Zonal
- High availability option
- Backup and restore
- Encryption at rest
- Use cases: Content management, media rendering, analytics workloads

**Azure Files:**
- Fully managed file shares
- SMB and NFS protocols
- Tiers: Transaction optimized, Hot, Cool, Premium
- Azure File Sync for hybrid scenarios
- Backup and restore
- Encryption at rest
- Use cases: Lift-and-shift applications, shared application settings, diagnostics data

**Key Concepts:**
- **POSIX Compliance:** Standard file system interface
- **Mount Targets:** Network endpoints for file system access
- **Performance Classes:** Optimized for latency, throughput, or IOPS
- **Shared Access:** Multiple instances accessing same file system

---

## Cold/Archival Storage

### Glacier, Deep Archive, Nearline

**AWS S3 Glacier:**
- Retrieval options:
  - **Expedited:** 1-5 minutes
  - **Standard:** 3-5 hours
  - **Bulk:** 5-12 hours
- Use cases: Long-term backup, archive, compliance

**AWS S3 Glacier Deep Archive:**
- Lowest cost storage class
- Retrieval time: 12 hours
- 99.999999999% durability
- Use cases: Long-term retention, regulatory compliance

**GCP Nearline:**
- 30-day minimum storage duration
- Use cases: Backup, disaster recovery
- Access time: Milliseconds

**GCP Coldline:**
- 90-day minimum storage duration
- Lower cost than Nearline
- Use cases: Backup, disaster recovery, archive

**GCP Archive:**
- 365-day minimum storage duration
- Lowest cost
- Retrieval time: Minutes
- Use cases: Long-term archive, compliance

**Azure Archive:**
- Lowest cost tier
- Retrieval time: Hours (Standard priority) or Days (High priority)
- Minimum 180 days retention
- Use cases: Long-term retention, compliance, backup archives

**Retrieval Times & Cost Trade-offs:**
- Faster retrieval = Higher cost
- Longer retrieval = Lower cost
- Consider access patterns when choosing tier
- Lifecycle policies for automatic tiering

---

## Data Replication & Redundancy

### AZ vs Region Replication

**Availability Zone (AZ) Replication:**
- Multiple AZs within same region
- Synchronous replication
- Lower latency
- Protects against AZ failures
- Use cases: High availability, database replication

**Cross-Region Replication:**
- Multiple geographic regions
- Asynchronous replication
- Higher latency
- Protects against region-wide failures
- Use cases: Disaster recovery, global content distribution, compliance (data residency)

**Replication Strategies:**
- **Synchronous:** Real-time, consistent, higher latency
- **Asynchronous:** Eventual consistency, lower latency
- **Active-Active:** Both regions serve traffic
- **Active-Passive:** One region serves, other is standby

---

## Storage Tiering & Lifecycle Management

### Automatic Tiering

**Lifecycle Policies:**
- Automatic transitions between storage classes
- Based on: Age, access patterns, rules
- Cost optimization
- Example: Move to IA after 30 days, archive after 90 days

**Storage Tiering Strategy:**
1. **Hot/Frequently Accessed:** Standard tier
2. **Warm/Occasionally Accessed:** Infrequent Access tier
3. **Cold/Rarely Accessed:** Archive tier
4. **Very Cold/Long-term:** Deep Archive tier

**Best Practices:**
- Analyze access patterns
- Set appropriate transition rules
- Monitor lifecycle transitions
- Consider retrieval costs
- Test restoration procedures

---

## Encryption

### At Rest vs In Transit

**Encryption at Rest:**
- Data encrypted while stored
- Options:
  - **Provider-managed keys:** Automatic, no management
  - **Customer-managed keys:** Full control, key rotation
  - **Customer-provided keys:** Bring your own keys
- Key Management Service (KMS) integration
- Transparent to applications (usually)

**Encryption in Transit:**
- Data encrypted during transmission
- TLS/SSL protocols
- HTTPS for web traffic
- VPN for private connections
- Always enable for sensitive data

**KMS Integration:**
- AWS KMS, GCP Cloud KMS, Azure Key Vault
- Centralized key management
- Key rotation policies
- Access control and audit logging
- Integration with storage services

---

## Hybrid Storage Solutions

### On-Prem + Cloud Sync

**Hybrid Storage Patterns:**
- **Cloud Backup:** Regular backups to cloud
- **Cloud Tiering:** Hot data on-prem, cold in cloud
- **Synchronization:** Bidirectional sync
- **Archive to Cloud:** Long-term storage in cloud

**Use Cases:**
- Compliance requirements
- Bandwidth optimization
- Cost optimization
- Disaster recovery
- Migration strategy

**Tools & Services:**
- AWS Storage Gateway
- Azure File Sync
- GCP Transfer Service
- Third-party tools (rsync, rclone, etc.)

---

## Storage Best Practices

1. **Choose Right Storage Type:**
   - Object storage for unstructured data
   - Block storage for databases and applications
   - File storage for shared file systems

2. **Optimize Costs:**
   - Use lifecycle policies
   - Choose appropriate storage classes
   - Delete unused resources
   - Compress data when possible

3. **Ensure Durability:**
   - Enable versioning for critical data
   - Use replication for high availability
   - Regular backups and snapshots
   - Test restore procedures

4. **Security:**
   - Enable encryption at rest and in transit
   - Use IAM policies and bucket/container policies
   - Enable access logging
   - Regular security audits

5. **Performance:**
   - Choose appropriate storage type for workload
   - Use CDN for static content
   - Optimize for your access patterns
   - Monitor and tune performance
