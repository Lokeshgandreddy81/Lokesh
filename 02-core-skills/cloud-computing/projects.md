# Capstone Cloud Projects

## Cloud Projects Overview

Hands-on projects are essential for mastering cloud computing. These capstone projects provide practical experience building real-world applications on cloud platforms. Each project demonstrates different cloud concepts and best practices.

---

## Project 1: Deploy URL Shortener on AWS

### EC2 → ALB → RDS → CloudWatch

**Project Description:**
Build a URL shortener service (like bit.ly) using AWS infrastructure. This project demonstrates compute, load balancing, databases, and monitoring.

**Architecture:**
- **EC2:** Web application servers
- **ALB (Application Load Balancer):** Distribute traffic across EC2 instances
- **RDS (Relational Database Service):** Store URLs and mappings
- **CloudWatch:** Monitoring and logging
- **Auto Scaling Group:** Scale EC2 instances based on demand
- **VPC:** Network isolation and security

**Implementation Steps:**

1. **Setup VPC:**
   - Create VPC with public and private subnets
   - Internet Gateway for public subnets
   - NAT Gateway for private subnets
   - Security groups for EC2 and RDS

2. **Setup RDS:**
   - Create RDS MySQL/PostgreSQL instance
   - Place in private subnet
   - Configure security group
   - Create database and tables

3. **Deploy Application:**
   - Create EC2 instances (Auto Scaling Group)
   - Install application (Node.js, Python, etc.)
   - Configure application to connect to RDS
   - Store application code (S3 or CodeDeploy)

4. **Setup Load Balancer:**
   - Create Application Load Balancer
   - Configure target group with EC2 instances
   - Set up health checks
   - Configure listener rules

5. **Monitoring:**
   - CloudWatch metrics (CPU, memory, request count)
   - CloudWatch Logs (application logs)
   - CloudWatch Alarms (alert on high CPU, errors)
   - Dashboard for visualization

6. **Auto Scaling:**
   - Create launch template
   - Configure Auto Scaling Group
   - Set scaling policies (CPU-based)
   - Test scaling

**Key Learning:**
- VPC networking
- Load balancing
- Database setup
- Auto scaling
- Monitoring and alerting

**Extensions:**
- Add CloudFront CDN
- Implement caching (ElastiCache)
- Add SSL/TLS (ACM)
- Implement CI/CD pipeline
- Add custom domain (Route 53)

---

## Project 2: Serverless Image Processor

### S3 Trigger → Lambda → DynamoDB → CloudFront

**Project Description:**
Build a serverless image processing pipeline that automatically resizes and optimizes images when uploaded to S3. This project demonstrates serverless architecture, event-driven processing, and NoSQL databases.

**Architecture:**
- **S3:** Store original and processed images
- **Lambda:** Process images (resize, optimize)
- **DynamoDB:** Store image metadata
- **CloudFront:** CDN for image delivery
- **API Gateway:** REST API for image management
- **S3 Events:** Trigger Lambda on image upload

**Implementation Steps:**

1. **Setup S3 Buckets:**
   - Create source bucket for uploads
   - Create destination bucket for processed images
   - Configure bucket policies
   - Enable versioning

2. **Create Lambda Function:**
   - Function to resize/optimize images
   - Use image processing library (Pillow, Sharp)
   - Process multiple sizes (thumbnail, medium, large)
   - Upload processed images to destination bucket
   - Store metadata in DynamoDB

3. **Setup DynamoDB:**
   - Create table for image metadata
   - Partition key: image_id
   - Attributes: original_url, processed_urls, upload_date, etc.
   - Configure TTL if needed

4. **Configure S3 Events:**
   - S3 event notification → Lambda
   - Trigger on object creation
   - Filter by file extension (.jpg, .png)

5. **Setup API Gateway:**
   - REST API for image management
   - GET /images/{id} - Get image metadata
   - POST /images - Upload image (pre-signed URL)
   - DELETE /images/{id} - Delete image
   - Integrate with Lambda

6. **Setup CloudFront:**
   - Distribution for processed images bucket
   - Cache images at edge
   - Custom domain (optional)
   - SSL/TLS certificate

7. **Monitoring:**
   - CloudWatch metrics (Lambda invocations, errors)
   - CloudWatch Logs (Lambda logs)
   - X-Ray tracing (optional)

**Key Learning:**
- Serverless architecture
- Event-driven processing
- DynamoDB NoSQL database
- API Gateway
- Image processing
- CDN integration

**Extensions:**
- Add image recognition (Rekognition)
- Add face detection
- Implement batch processing
- Add authentication (Cognito)
- Add image search functionality

---

## Project 3: Kubernetes Microservices Deployment

### EKS/GKE → Istio → Prometheus/Grafana

**Project Description:**
Deploy a microservices application on Kubernetes (EKS or GKE) with service mesh (Istio) and observability (Prometheus/Grafana). This project demonstrates container orchestration, microservices, service mesh, and monitoring.

**Architecture:**
- **Kubernetes Cluster:** EKS (AWS) or GKE (GCP)
- **Microservices:** Multiple containerized services
- **Istio:** Service mesh for traffic management and security
- **Prometheus:** Metrics collection
- **Grafana:** Metrics visualization
- **Container Registry:** ECR or GCR for container images

**Implementation Steps:**

1. **Setup Kubernetes Cluster:**
   - Create EKS or GKE cluster
   - Configure node groups
   - Setup kubectl access
   - Verify cluster connectivity

2. **Containerize Application:**
   - Create Dockerfiles for each service
   - Build container images
   - Push to container registry (ECR/GCR)
   - Test images locally

3. **Deploy Microservices:**
   - Create Kubernetes deployments
   - Create services (ClusterIP, LoadBalancer)
   - Configure resource limits
   - Deploy to cluster

4. **Install Istio:**
   - Install Istio in cluster
   - Enable automatic sidecar injection
   - Configure virtual services
   - Configure destination rules

5. **Setup Service Mesh:**
   - Configure traffic routing (A/B testing, canary)
   - Configure circuit breakers
   - Configure mTLS for service-to-service communication
   - Configure ingress gateway

6. **Setup Monitoring:**
   - Install Prometheus
   - Install Grafana
   - Configure Prometheus to scrape metrics
   - Create Grafana dashboards
   - Setup alerts

7. **CI/CD Pipeline:**
   - Build and push images on code change
   - Deploy to Kubernetes
   - Use Helm charts or Kustomize
   - Automated testing

**Key Learning:**
- Kubernetes deployment
- Microservices architecture
- Service mesh (Istio)
- Container orchestration
- Observability (Prometheus, Grafana)
- CI/CD for Kubernetes

**Extensions:**
- Add Jaeger for distributed tracing
- Implement GitOps (ArgoCD, Flux)
- Add security scanning
- Implement blue/green deployments
- Add horizontal pod autoscaling

---

## Project 4: Multi-Region E-Commerce App

### Route53 Geo-Routing → RDS Multi-AZ → S3 CRR

**Project Description:**
Build a highly available, multi-region e-commerce application. This project demonstrates global deployment, DNS routing, database replication, and disaster recovery.

**Architecture:**
- **Route 53:** Geo-routing and failover
- **Multi-Region Deployment:** Primary and secondary regions
- **RDS Multi-AZ:** Database replication within region
- **RDS Cross-Region Replication:** Database replication across regions
- **S3 Cross-Region Replication (CRR):** Asset replication
- **CloudFront:** Global CDN
- **Application Load Balancers:** Per region

**Implementation Steps:**

1. **Setup Primary Region (US-East):**
   - VPC with public and private subnets
   - Application Load Balancer
   - EC2 instances (Auto Scaling Group)
   - RDS Multi-AZ database
   - S3 bucket for assets

2. **Setup Secondary Region (EU-West):**
   - Replicate VPC setup
   - Application Load Balancer
   - EC2 instances
   - RDS read replica (cross-region)
   - S3 bucket with CRR

3. **Database Replication:**
   - RDS Multi-AZ in primary region
   - RDS read replica in secondary region
   - Configure replication lag monitoring
   - Test failover procedures

4. **S3 Cross-Region Replication:**
   - Enable CRR on primary bucket
   - Replicate to secondary region
   - Configure replication rules
   - Test replication

5. **Route 53 Configuration:**
   - Create hosted zone
   - Geo-location routing:
     - US → Primary region ALB
     - EU → Secondary region ALB
     - Default → Primary region
   - Health checks for failover
   - Failover routing (primary → secondary)

6. **CloudFront Distribution:**
   - Global CDN
   - Origin: S3 buckets
   - Multiple origins (failover)
   - Cache policies

7. **Monitoring:**
   - CloudWatch in both regions
   - Route 53 health checks
   - RDS replication monitoring
   - S3 replication monitoring
   - Cross-region dashboard

8. **Testing:**
   - Test geo-routing
   - Test failover (simulate primary region failure)
   - Test database replication
   - Test S3 replication
   - Load testing

**Key Learning:**
- Multi-region deployment
- DNS routing (geo-routing, failover)
- Database replication (Multi-AZ, cross-region)
- S3 cross-region replication
- High availability
- Disaster recovery

**Extensions:**
- Add more regions
- Implement session replication (ElastiCache)
- Add WAF (Web Application Firewall)
- Implement blue/green deployments
- Add multi-region monitoring

---

## Project 5: Cost-Optimized Data Pipeline

### Kinesis/PubSub → Lambda/Dataflow → BigQuery/Redshift

**Project Description:**
Build a cost-optimized data pipeline that ingests streaming data, processes it, and stores it in a data warehouse. This project demonstrates streaming data, serverless processing, and data analytics.

**Architecture:**
- **Data Ingestion:** Kinesis (AWS) or Pub/Sub (GCP)
- **Stream Processing:** Lambda/Dataflow
- **Data Warehouse:** BigQuery (GCP) or Redshift (AWS)
- **Data Lake:** S3 (AWS) or Cloud Storage (GCP)
- **Monitoring:** CloudWatch/Cloud Monitoring

**Implementation Steps:**

1. **Setup Data Ingestion:**
   - **AWS:** Kinesis Data Streams
   - **GCP:** Pub/Sub topic
   - Create stream/topic
   - Configure partitions/shards
   - Test data ingestion

2. **Setup Data Processing:**
   - **AWS:** Lambda function (Kinesis trigger)
   - **GCP:** Dataflow pipeline (Pub/Sub source)
   - Transform and enrich data
   - Filter and validate data
   - Handle errors (dead letter queue)

3. **Setup Data Warehouse:**
   - **AWS:** Redshift cluster
   - **GCP:** BigQuery dataset
   - Create tables/schemas
   - Configure access controls
   - Setup monitoring

4. **Data Lake (Optional):**
   - Store raw data in S3/Cloud Storage
   - Partition data by date
   - Use lifecycle policies
   - Enable analytics on data lake

5. **Data Pipeline:**
   - Ingest → Process → Store
   - Error handling and retries
   - Monitoring and alerting
   - Cost optimization:
     - Use spot instances (Dataflow)
     - Right-size resources
     - Optimize queries
     - Use appropriate storage classes

6. **Monitoring:**
   - Monitor ingestion rate
   - Monitor processing lag
   - Monitor errors
   - Monitor costs
   - Setup alerts

7. **Analytics:**
   - Query data warehouse
   - Create dashboards
   - Scheduled reports
   - Ad-hoc analysis

**Key Learning:**
- Streaming data ingestion
- Stream processing
- Data warehouses (BigQuery, Redshift)
- Data pipelines
- Cost optimization
- Analytics

**Extensions:**
- Add real-time analytics (Kinesis Analytics)
- Implement data quality checks
- Add machine learning predictions
- Implement data governance
- Add data visualization (Tableau, Looker)

---

## Project Implementation Guidelines

**General Steps:**
1. Plan architecture
2. Setup cloud accounts and services
3. Implement incrementally
4. Test each component
5. Monitor and optimize
6. Document architecture and decisions

**Best Practices:**
- Use Infrastructure as Code (Terraform, CloudFormation)
- Enable logging and monitoring from start
- Implement security best practices
- Optimize for cost
- Document everything
- Test disaster recovery
- Use version control
- Implement CI/CD

**Cost Management:**
- Use free tiers when possible
- Clean up resources when done
- Monitor costs regularly
- Use cost allocation tags
- Optimize resource usage
- Use spot instances for appropriate workloads

**Security:**
- Use IAM with least privilege
- Enable encryption at rest and in transit
- Use VPCs for network isolation
- Enable logging and monitoring
- Regular security audits
- Follow cloud security best practices

---

## Project Selection Guide

**For Beginners:**
- Start with Project 1 (URL Shortener)
- Focus on understanding basic services
- Gradually add complexity

**For Intermediate:**
- Projects 2 and 3 (Serverless, Kubernetes)
- Focus on architecture patterns
- Learn advanced features

**For Advanced:**
- Projects 4 and 5 (Multi-Region, Data Pipeline)
- Focus on production-ready systems
- Optimize for scale and cost

**Learning Path:**
1. Master basics (VPC, EC2, S3, RDS)
2. Learn serverless (Lambda, API Gateway)
3. Learn containers (Docker, Kubernetes)
4. Learn advanced topics (multi-region, data)
5. Build complex systems
