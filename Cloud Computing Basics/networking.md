# Cloud Networking

## Networking Overview

Cloud networking enables secure, scalable, and reliable communication between cloud services, users, and data centers. Understanding networking concepts is essential for designing secure and performant cloud architectures.

---

## VPC Fundamentals

### Subnets, Routing Tables, NAT Gateways, Internet Gateways

**Virtual Private Cloud (VPC):**
- Isolated virtual network in the cloud
- Complete control over networking environment
- Custom IP address ranges
- Multiple subnets per VPC
- Region-specific (can span multiple AZs)

**Subnets:**
- **Public Subnets:** Direct route to internet via Internet Gateway
- **Private Subnets:** No direct internet access (use NAT Gateway)
- **Isolated Subnets:** No internet access at all
- CIDR blocks for IP addressing
- Route tables control traffic flow
- One subnet per Availability Zone (usually)

**Routing Tables:**
- Define how traffic is routed
- Route table per subnet
- Default route table and custom route tables
- Routes: Destination CIDR → Target (IGW, NAT, VPC peering, etc.)

**Internet Gateway (IGW):**
- Provides internet access to VPC
- One per VPC
- Public IP addresses for instances
- Two-way communication (inbound and outbound)

**NAT Gateway:**
- Network Address Translation for private subnets
- Allows outbound internet access
- Prevents inbound internet access
- High availability (one per AZ)
- Managed service (vs NAT Instance)

**Key Concepts:**
- **CIDR Blocks:** IP address ranges (e.g., 10.0.0.0/16)
- **IPv4:** Primary addressing scheme
- **IPv6:** Future-proofing, larger address space
- **Elastic IPs:** Static public IP addresses (AWS)

---

## IP Addressing

### CIDR, Private IP Ranges, Elastic IPs

**CIDR (Classless Inter-Domain Routing):**
- Notation: IP address/prefix length (e.g., 10.0.0.0/16)
- Prefix length determines subnet size
- Examples:
  - /16 = 65,536 addresses
  - /24 = 256 addresses
  - /32 = Single host

**Private IP Ranges (RFC 1918):**
- **10.0.0.0/8:** 10.0.0.0 to 10.255.255.255 (16,777,216 addresses)
- **172.16.0.0/12:** 172.16.0.0 to 172.31.255.255 (1,048,576 addresses)
- **192.168.0.0/16:** 192.168.0.0 to 192.168.255.255 (65,536 addresses)
- Not routable on public internet
- Used for internal network addressing

**Elastic IPs (AWS):**
- Static public IP addresses
- Can be associated with instances
- Reassignable between instances
- Small charge when not associated

**Public vs Private IPs:**
- **Public IP:** Routable on internet, can receive inbound connections
- **Private IP:** Internal only, not routable on internet
- NAT Gateway translates private to public for outbound

---

## Load Balancers

### ELB/ALB/NLB vs GCP/Azure Equivalents

**AWS Load Balancers:**

**Classic Load Balancer (CLB):**
- Legacy, Layer 4 and Layer 7
- Basic routing
- Being phased out

**Application Load Balancer (ALB):**
- Layer 7 (HTTP/HTTPS)
- Path-based routing
- Host-based routing
- Container support (ECS, EKS, EC2)
- Integration with AWS WAF

**Network Load Balancer (NLB):**
- Layer 4 (TCP/UDP)
- Ultra-low latency
- Static IP per AZ
- Preserves source IP
- High throughput (millions of requests/second)

**Gateway Load Balancer (GWLB):**
- Transparent network gateway
- Third-party virtual appliances
- Layer 3/4 inspection

**GCP Load Balancing:**
- **Global Load Balancing:** HTTP(S), SSL Proxy, TCP Proxy
- **Regional Load Balancing:** Network, Internal
- **Regional External:** Standard Network, Internal
- Health checks and auto-scaling integration
- Cloud CDN integration

**Azure Load Balancing:**
- **Public Load Balancer:** Internet-facing
- **Internal Load Balancer:** Private VNet
- **Application Gateway:** Layer 7, WAF, SSL termination
- **Traffic Manager:** DNS-based global load balancing
- **Front Door:** Global load balancer with WAF

**Load Balancing Features:**
- Health checks
- SSL/TLS termination
- Session affinity (sticky sessions)
- Path-based routing
- Host-based routing
- Auto-scaling integration

---

## DNS & Cloud DNS

### Route53, Cloud DNS, Azure DNS

**AWS Route 53:**
- Scalable DNS web service
- Domain registration
- DNS routing policies:
  - Simple
  - Weighted
  - Latency-based
  - Failover
  - Geolocation
  - Geoproximity
  - Multivalue answer
- Health checks
- Private DNS for VPCs
- TTL (Time To Live) configuration

**GCP Cloud DNS:**
- Scalable DNS service
- Public and private zones
- DNS routing policies:
  - Round robin
  - Weighted
  - Failover
  - Geolocation
- Health checks
- Integration with GKE
- TTL configuration

**Azure DNS:**
- DNS hosting service
- Public and private zones
- Alias records for Azure resources
- Anycast DNS network
- TTL configuration

**Key Concepts:**
- **TTL (Time To Live):** How long DNS records are cached
- **Failover Routing:** Automatic failover to backup resources
- **Geo-Routing:** Route based on user location
- **Health Checks:** Monitor resource health for routing decisions

---

## Peering & Transit

### VPC Peering, Interconnects, VPNs, Direct Connect/ExpressRoute

**VPC Peering:**
- Connect two VPCs privately
- Same or different AWS accounts/regions
- No transitive peering (A→B→C requires A→C)
- CIDR blocks must not overlap
- Route tables must be configured
- Use cases: Multi-VPC architectures, shared resources

**Transit Gateway:**
- Central hub for VPC and VPN connections
- Simplifies network topology
- Transitive routing
- Route tables per connection
- Multicast support
- Use cases: Hub-and-spoke architecture

**VPN (Virtual Private Network):**
- **Site-to-Site VPN:** Connect on-premises to cloud
- **Client VPN:** Remote user access
- IPsec protocol
- Tunnels for encrypted communication
- AWS: VPN Gateway, Customer Gateway
- GCP: Cloud VPN
- Azure: VPN Gateway

**Direct Connect / ExpressRoute / Cloud Interconnect:**
- Dedicated network connection
- Bypass public internet
- Lower latency, higher bandwidth
- More consistent performance
- Private connectivity
- Use cases: High-volume data transfer, compliance requirements

**Interconnects:**
- GCP: Dedicated Interconnect, Partner Interconnect
- Direct physical connection to Google network
- 10 Gbps or 100 Gbps links
- SLA-backed performance

---

## Firewalls & Security Groups

### Security Groups vs NACLs

**Security Groups:**
- Stateful firewall
- Instance-level (can attach to multiple instances)
- Default deny, explicit allow
- Rules: Inbound and outbound
- Return traffic automatically allowed
- AWS: Security Groups
- GCP: Firewall Rules (network tags)
- Azure: Network Security Groups (NSG)

**Network ACLs (NACLs - AWS):**
- Stateless firewall
- Subnet-level
- Default allow, explicit deny
- Rules: Inbound and outbound (separate)
- Return traffic must be explicitly allowed
- Rule numbers for ordering

**East-West vs North-South Traffic:**
- **North-South:** Traffic between VPC and internet/external
- **East-West:** Traffic within VPC (between instances)
- Both need security controls
- East-West often overlooked

**Best Practices:**
- Least privilege principle
- Security groups preferred over NACLs (stateful)
- Use network segmentation
- Regular security audits
- Principle of least privilege
- Use security group references instead of IPs when possible

---

## Service Endpoints & PrivateLink

### Private Service Access

**VPC Endpoints (AWS):**
- Private connectivity to AWS services
- Gateway endpoints: S3, DynamoDB (free)
- Interface endpoints: Other AWS services (charged)
- No internet gateway, NAT, or VPN required
- Private IP addresses
- Use cases: Compliance, cost savings, security

**Private Service Connect (GCP):**
- Private access to Google and third-party services
- VPC peering alternative
- Private IP addresses
- No egress charges
- Use cases: Private service access

**Private Link (Azure):**
- Private connectivity to Azure services
- Private endpoint for PaaS services
- Private IP in your VNet
- No public internet exposure
- Use cases: Enhanced security, compliance

**Benefits:**
- Enhanced security
- Lower latency
- Cost savings (no egress charges)
- Compliance (data doesn't traverse public internet)
- Simplified networking

---

## Content Delivery Network (CDN)

### CloudFront, Cloud CDN, Azure CDN

**AWS CloudFront:**
- Global content delivery network
- Edge locations worldwide
- Integration with S3, ALB, EC2, Lambda@Edge
- SSL/TLS termination
- WAF integration
- Signed URLs and cookies
- Cache behaviors and invalidations
- Origin failover
- Pricing: Data transfer and requests

**GCP Cloud CDN:**
- Global content delivery
- Integration with Cloud Storage, Cloud Load Balancing
- Cache invalidation
- Signed URLs
- Origin failover
- Pricing: Data transfer and requests

**Azure CDN:**
- Global content delivery
- Multiple providers (Standard Microsoft, Premium Verizon, Standard Akamai)
- Integration with Azure Storage, Web Apps
- Custom domains and SSL
- Cache rules and purging
- WAF (Premium Verizon)
- Pricing: Data transfer and requests

**CDN Benefits:**
- Reduced latency
- Lower bandwidth costs
- Higher availability
- DDoS protection (with WAF)
- SSL/TLS termination

**CDN Use Cases:**
- Static content (images, CSS, JS)
- Video streaming
- Software distribution
- API acceleration
- Dynamic content caching

---

## HTTP/2 & HTTP/3 over Cloud Edges

### Latency Improvements

**HTTP/2:**
- Multiplexing (multiple requests over single connection)
- Header compression
- Server push
- Binary protocol
- Supported by most CDNs

**HTTP/3:**
- Built on QUIC protocol
- UDP-based (vs TCP)
- Reduced connection establishment time
- Better performance over lossy networks
- Encryption built-in
- Growing support in CDNs

**Cloud Edge Benefits:**
- Edge locations closer to users
- HTTP/2 and HTTP/3 support
- Reduced latency
- Better performance
- Global distribution

---

## Networking Best Practices

1. **Design for Security:**
   - Use private subnets for resources
   - Implement least privilege for security groups
   - Use VPC endpoints for AWS services
   - Enable flow logs for monitoring

2. **Optimize for Performance:**
   - Use CDN for static content
   - Choose appropriate load balancer
   - Consider multi-AZ deployment
   - Use PrivateLink for service access

3. **Plan IP Addressing:**
   - Use appropriate CIDR blocks
   - Avoid overlapping ranges
   - Plan for growth
   - Document IP allocations

4. **High Availability:**
   - Deploy across multiple AZs
   - Use health checks
   - Implement failover mechanisms
   - Test disaster recovery

5. **Cost Optimization:**
   - Use VPC endpoints to avoid NAT costs
   - Optimize data transfer
   - Use CDN to reduce origin load
   - Monitor and optimize network costs
