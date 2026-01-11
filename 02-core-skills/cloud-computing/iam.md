# Identity & Access Management (IAM)

## IAM Overview

Identity and Access Management (IAM) is a framework for managing who has access to what resources in a cloud environment. Proper IAM implementation is critical for security, compliance, and operational efficiency.

---

## IAM Basics

### Principals, Policies, Allow/Deny

**Principals (Identities):**
- **Users:** Individual people or applications
- **Groups:** Collection of users (for easier permission management)
- **Roles:** Assumed by users, services, or applications (temporary credentials)
- **Service Accounts (GCP):** Non-human accounts for services/applications

**Policies:**
- JSON documents that define permissions
- Attach to users, groups, or roles
- Explicit allow or deny
- Deny always overrides allow
- Policy evaluation: Explicit deny → Explicit allow → Default deny

**Policy Structure:**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::my-bucket/*"
    }
  ]
}
```

**Key Concepts:**
- **Effect:** Allow or Deny
- **Action:** What operations are allowed
- **Resource:** Which resources the policy applies to
- **Principal:** Who the policy applies to (in resource-based policies)

---

## Fine-Grained Permissions

### Least Privilege, Resource-Level IAM

**Least Privilege Principle:**
- Grant minimum permissions necessary
- Regular permission audits
- Remove unused permissions
- Start restrictive, add permissions as needed

**Resource-Level IAM:**
- Policies attached to resources (not just identities)
- Example: S3 bucket policies, SNS topic policies
- More granular control
- Use cases: Cross-account access, service-to-service access

**Permission Granularity:**
- **Service Level:** All actions on a service
- **Action Level:** Specific actions (e.g., s3:GetObject)
- **Resource Level:** Specific resources (e.g., specific bucket)
- **Condition Level:** Based on conditions (time, IP, tags)

**IAM Policy Conditions:**
- IP address restrictions
- Time-based access
- MFA requirements
- Source IP
- Request tags
- Encryption context

---

## Temporary Credentials

### STS, AssumeRole, Workload Identity Federation

**Security Token Service (STS - AWS):**
- Provides temporary security credentials
- Time-limited (15 minutes to 12 hours)
- More secure than long-term credentials
- Use cases: Cross-account access, federated access

**AssumeRole:**
- Assume IAM roles temporarily
- Returns temporary credentials (access key, secret key, session token)
- Role trust policy defines who can assume
- External ID for third-party access
- Session duration configuration

**Workload Identity Federation (GCP):**
- Exchange external credentials for GCP credentials
- No service account keys
- Integration with AWS, Azure AD, OIDC providers
- More secure than service account keys
- Use cases: Multi-cloud, CI/CD pipelines

**Benefits of Temporary Credentials:**
- Enhanced security (time-limited)
- No credential storage
- Automatic rotation
- Audit trail
- Principle of least privilege

---

## Multi-Factor Authentication (MFA)

### MFA, Key Rotation, Secrets Management

**Multi-Factor Authentication (MFA):**
- Additional security layer beyond passwords
- Something you know (password) + something you have (device)
- Required for privileged operations
- Supported methods:
  - Virtual MFA devices (authenticator apps)
  - Hardware MFA devices (U2F, FIDO2)
  - SMS (less secure, not recommended)

**Key Rotation:**
- Regular rotation of access keys
- Automatic rotation policies
- Rotate before expiration
- AWS: IAM access key rotation
- GCP: Service account key rotation
- Azure: Key rotation policies

**Secrets Management:**
- **AWS Secrets Manager:** Store and rotate secrets (RDS passwords, API keys)
- **GCP Secret Manager:** Store API keys, passwords, certificates
- **Azure Key Vault:** Secrets, keys, certificates
- **HashiCorp Vault:** Open-source secrets management
- Benefits:
  - Centralized secrets storage
  - Automatic rotation
  - Audit logging
  - Access control

**Best Practices:**
- Enable MFA for all users
- Require MFA for sensitive operations
- Rotate credentials regularly
- Use secrets manager for application secrets
- Never hardcode credentials

---

## Service-to-Service Identity

### IAM Roles for EC2/EKS, Workload Identity

**IAM Roles for EC2 (AWS):**
- Attach IAM role to EC2 instance
- Instance profile (container for role)
- Temporary credentials via instance metadata
- No access keys needed
- Automatic credential rotation
- Use cases: Application access to AWS services

**IAM Roles for EKS (AWS):**
- IRSA (IAM Roles for Service Accounts)
- Associate IAM role with Kubernetes service account
- Pod-level permissions
- More secure than instance roles
- Fine-grained permissions per pod

**Workload Identity (GCP):**
- Bind Kubernetes service accounts to GCP service accounts
- Pod-level access control
- No service account keys
- Automatic credential management
- Use cases: GKE applications accessing GCP services

**Benefits:**
- No credential management
- Automatic rotation
- Fine-grained permissions
- Audit trail
- Enhanced security

---

## Organization-Wide IAM

### Organization Policies, SCPs, RBAC vs ABAC

**AWS Organizations:**
- Centralized account management
- Service Control Policies (SCPs)
- Consolidated billing
- Account structure (OU, accounts)
- Cross-account roles

**Service Control Policies (SCPs):**
- Guardrails for accounts in organization
- Maximum permissions (cannot grant what SCP denies)
- Applied to OU or account
- Use cases: Prevent certain actions, enforce policies

**GCP Organization Policies:**
- Constraint policies at organization/folder/project level
- Examples: Enforce certain configurations, restrict APIs
- Hierarchical inheritance
- Use cases: Security, compliance, governance

**RBAC (Role-Based Access Control):**
- Permissions based on roles
- User → Role → Permissions
- Simpler to manage
- Less flexible
- Examples: Admin, Developer, ReadOnly

**ABAC (Attribute-Based Access Control):**
- Permissions based on attributes
- User attributes + Resource attributes
- More flexible
- More complex
- Examples: Department, Project, Environment tags
- Use cases: Dynamic permissions, multi-tenant

---

## Audit Logging & Compliance

### CloudTrail, Cloud Audit Logs, Azure Monitor Logs

**AWS CloudTrail:**
- API call logging
- Who, what, when, where
- Event history (90 days free)
- Log file delivery to S3
- CloudTrail Insights (anomaly detection)
- Use cases: Security audits, compliance, troubleshooting

**GCP Cloud Audit Logs:**
- Admin Activity logs (always on)
- Data Access logs (opt-in)
- System Event logs
- Export to BigQuery, Cloud Storage, Pub/Sub
- Use cases: Compliance, security monitoring

**Azure Monitor Logs:**
- Activity logs
- Diagnostic logs
- Export to Log Analytics, Storage, Event Hubs
- Use cases: Auditing, troubleshooting

**Compliance Frameworks:**
- **GDPR:** Data protection and privacy
- **HIPAA:** Healthcare data protection
- **PCI DSS:** Payment card data security
- **SOC 2:** Security, availability, confidentiality
- **ISO 27001:** Information security management

**Audit Log Best Practices:**
- Enable audit logging for all resources
- Centralize logs
- Secure log storage
- Monitor for suspicious activity
- Regular log reviews
- Compliance reporting

---

## IAM Best Practices

1. **Use Least Privilege:**
   - Grant minimum necessary permissions
   - Regular permission audits
   - Remove unused permissions

2. **Enable MFA:**
   - Require MFA for all users
   - Require MFA for sensitive operations
   - Use hardware MFA when possible

3. **Use Roles:**
   - Prefer roles over users for applications
   - Use temporary credentials
   - Avoid long-term access keys

4. **Rotate Credentials:**
   - Regular key rotation
   - Automatic rotation when possible
   - Rotate compromised credentials immediately

5. **Monitor & Audit:**
   - Enable audit logging
   - Monitor for suspicious activity
   - Regular access reviews
   - Automated alerts for privilege escalation

6. **Organize with Groups/Roles:**
   - Use groups for user permissions
   - Use roles for service permissions
   - Consistent naming conventions
   - Document permissions

7. **Use Secrets Manager:**
   - Store secrets in secrets manager
   - Enable automatic rotation
   - Never hardcode credentials
   - Use environment variables or configuration files

8. **Test Permissions:**
   - Test permissions before deployment
   - Use IAM policy simulator
   - Regular permission testing
   - Document permission requirements
