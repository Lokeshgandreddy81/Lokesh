# Monitoring & Logging

## Monitoring & Logging Overview

Monitoring and logging provide visibility into cloud infrastructure and applications. Understanding the three pillars of observability (metrics, logs, traces) helps diagnose issues, optimize performance, and ensure reliability.

---

## Three Pillars of Observability

### Metrics, Logs, Traces

**Metrics:**
- Numerical data points over time
- Examples: CPU utilization, request rate, error rate, latency
- Time-series data
- Aggregated values (sum, average, min, max)
- Use cases: Performance monitoring, alerting, capacity planning

**Logs:**
- Discrete events with timestamps
- Text-based records
- Examples: Application logs, access logs, audit logs, error logs
- Structured (JSON) or unstructured (text)
- Use cases: Debugging, security audits, compliance

**Traces:**
- Request flows through distributed systems
- Track request path across services
- Show latency at each step
- Identify bottlenecks
- Use cases: Distributed system debugging, performance optimization

**The Three Pillars Together:**
- Metrics: What happened (aggregate view)
- Logs: What happened (detailed view)
- Traces: How it happened (request flow)
- Combined: Complete picture of system behavior

---

## CloudWatch, Stackdriver/Cloud Monitoring, Azure Monitor

### Dashboards, Alerts, Anomaly Detection

**AWS CloudWatch:**
- Metrics collection and monitoring
- Log aggregation and analysis
- Alarms and notifications
- Dashboards for visualization
- CloudWatch Logs Insights (query logs)
- CloudWatch Metrics Insights (query metrics)
- Custom metrics
- Integration with AWS services
- Pricing: Metrics, logs, dashboards, alarms

**GCP Cloud Monitoring (formerly Stackdriver):**
- Metrics, logs, and traces
- Dashboards and charts
- Alerting policies
- Uptime checks
- Error reporting
- Service monitoring
- Integration with GCP services
- Pricing: Metrics, logs, traces

**Azure Monitor:**
- Metrics and logs
- Application Insights (APM)
- Log Analytics
- Dashboards and workbooks
- Alerts and action groups
- VM insights and container insights
- Integration with Azure services
- Pricing: Metrics, logs, data ingestion

**Dashboards:**
- Visual representation of metrics
- Real-time or historical data
- Customizable widgets
- Multiple data sources
- Sharing and collaboration
- Use cases: System overview, performance trends, capacity planning

**Alerts:**
- Notifications when thresholds are exceeded
- Multiple notification channels (email, SMS, PagerDuty, Slack)
- Alert rules and conditions
- Severity levels
- Alert fatigue management
- Use cases: Issue detection, capacity warnings, cost alerts

**Anomaly Detection:**
- Machine learning-based detection
- Identify unusual patterns
- Reduce false positives
- Adaptive thresholds
- Use cases: Security monitoring, performance issues, cost anomalies

---

## Structured Logging

### Log Sinks, Exporting to ELK/BigQuery/SIEMs

**Structured Logging:**
- JSON format (preferred)
- Consistent field names
- Easier parsing and querying
- Better log aggregation
- Examples:
  ```json
  {
    "timestamp": "2024-01-01T00:00:00Z",
    "level": "ERROR",
    "service": "api",
    "message": "Database connection failed",
    "error": "Connection timeout",
    "request_id": "abc123"
  }
  ```

**Log Levels:**
- **DEBUG:** Detailed information for debugging
- **INFO:** General informational messages
- **WARN:** Warning messages (potential issues)
- **ERROR:** Error messages (actual problems)
- **FATAL:** Critical errors (application may stop)

**Log Sinks (GCP):**
- Export logs to destinations
- Sinks: Cloud Storage, BigQuery, Pub/Sub, Cloud Logging
- Filter logs before exporting
- Use cases: Long-term storage, analytics, compliance

**Exporting to External Systems:**

**ELK Stack (Elasticsearch, Logstash, Kibana):**
- Elasticsearch: Search and analytics engine
- Logstash: Log processing pipeline
- Kibana: Visualization and dashboards
- Use cases: Log aggregation, search, analysis

**BigQuery:**
- Export logs to BigQuery
- SQL queries on logs
- Long-term storage
- Analytics and reporting
- Use cases: Log analytics, compliance, reporting

**SIEM (Security Information and Event Management):**
- Splunk, IBM QRadar, ArcSight, etc.
- Security log analysis
- Threat detection
- Compliance reporting
- Use cases: Security monitoring, threat detection, compliance

**Best Practices:**
- Use structured logging (JSON)
- Include context (request ID, user ID, etc.)
- Set appropriate log levels
- Don't log sensitive information
- Use log rotation
- Export important logs to long-term storage

---

## Distributed Tracing

### X-Ray, OpenTelemetry, Jaeger

**Distributed Tracing:**
- Track request flows across services
- Show latency at each step
- Identify bottlenecks
- Understand service dependencies
- Debug distributed systems

**AWS X-Ray:**
- Distributed tracing service
- Request tracing across services
- Service map visualization
- Performance insights
- Integration with AWS services (Lambda, API Gateway, EC2)
- Custom instrumentation
- Sampling for cost control
- Pricing: Traces analyzed

**OpenTelemetry:**
- Open standard for observability
- Vendor-neutral
- Metrics, logs, traces
- SDKs for multiple languages
- Collector for data processing
- Export to multiple backends
- Use cases: Multi-cloud, vendor-agnostic tracing

**Jaeger:**
- Open-source distributed tracing
- Trace collection and storage
- Query and visualization UI
- Sampling strategies
- Integration with OpenTelemetry
- Use cases: Self-hosted tracing, development, testing

**Tracing Concepts:**
- **Trace:** Complete request flow
- **Span:** Individual operation in a trace
- **Parent/Child Spans:** Span relationships
- **Trace ID:** Unique identifier for a trace
- **Span ID:** Unique identifier for a span

**Tracing Best Practices:**
- Instrument all services
- Include relevant metadata
- Use sampling for high-volume services
- Track external dependencies
- Monitor trace volume and costs

---

## Billing/Cost Monitoring

### Cost Explorer, Budgets, FinOps Basics

**AWS Cost Explorer:**
- Visualize and analyze costs
- Cost and usage reports
- Forecasts and budgets
- Group by: Service, account, tag, etc.
- Custom date ranges
- Cost allocation tags
- Reserved instance recommendations

**GCP Billing:**
- Cost breakdown by service
- Budgets and alerts
- Billing export to BigQuery
- Cost allocation labels
- Pricing calculator
- Committed use discounts

**Azure Cost Management:**
- Cost analysis and reporting
- Budgets and alerts
- Cost allocation (tags, departments)
- Cost recommendations
- Cost alerts and budgets
- Pricing calculator

**Budgets:**
- Set spending limits
- Alerts when thresholds exceeded
- Forecasts based on usage trends
- Multiple budget types:
  - Cost budgets
  - Usage budgets
  - Reservation utilization budgets
- Actions: Email, SNS, automated actions

**FinOps (Financial Operations):**
- Cloud financial management discipline
- Principles:
  - Team ownership
  - Centralized team enables
  - Reports should be accessible and timely
- Practices:
  - Cost allocation (tags, labels)
  - Rightsizing
  - Reserved instances/savings plans
  - Spot instances
  - Cost optimization
  - Forecasting and budgeting

**Cost Monitoring Best Practices:**
- Enable cost allocation tags/labels
- Set budgets and alerts
- Regular cost reviews
- Use cost reports and dashboards
- Optimize based on recommendations
- Forecast and plan for costs

---

## SLOs/SLIs in Cloud Context

### Error Rate, Latency, Availability, Saturation Metrics

**SLI (Service Level Indicator):**
- Quantitative measure of service quality
- Examples:
  - Availability: Uptime percentage
  - Latency: Request response time
  - Error Rate: Percentage of failed requests
  - Throughput: Requests per second

**SLO (Service Level Objective):**
- Target value for an SLI
- Example: 99.9% availability, <200ms latency
- Usually includes time window (e.g., 30 days)
- Should be achievable and measurable

**SLA (Service Level Agreement):**
- Commitment between provider and customer
- Includes consequences if SLO not met (usually credits)
- Usually based on SLOs

**Common SLIs:**

**Availability:**
- Uptime percentage
- Formula: (Total time - Downtime) / Total time
- Example: 99.9% = 43.2 minutes downtime per month
- Measurement: Health checks, monitoring

**Latency:**
- Request response time
- P50, P95, P99 percentiles
- Example: P95 latency < 200ms
- Measurement: Request tracing, monitoring

**Error Rate:**
- Percentage of failed requests
- Formula: Failed requests / Total requests
- Example: < 0.1% error rate
- Measurement: HTTP status codes, application errors

**Throughput:**
- Requests per second
- Example: Handle 1000 RPS
- Measurement: Request rate metrics

**Saturation Metrics:**
- Resource utilization
- CPU, memory, disk, network
- Example: CPU < 80%
- Measurement: Resource metrics

**Best Practices:**
- Define SLIs based on user experience
- Set realistic SLOs
- Monitor SLIs continuously
- Alert when SLO at risk
- Review and adjust SLOs regularly

---

## Chaos Engineering in Cloud

### Fault Injection Simulator, Chaos Monkey

**Chaos Engineering:**
- Practice of intentionally injecting failures
- Test system resilience
- Identify weaknesses before production incidents
- Build confidence in system behavior

**AWS Fault Injection Simulator (FIS):**
- Managed chaos engineering service
- Inject faults into AWS resources
- Pre-defined and custom actions
- Safety mechanisms (stop conditions, rollback)
- Experiment templates
- Integration with CloudWatch

**Chaos Monkey:**
- Netflix's chaos engineering tool
- Randomly terminates instances
- Tests resilience to instance failures
- Part of Netflix's Simian Army
- Open-source implementations available

**Chaos Engineering Principles:**
1. Start with hypothesis about system behavior
2. Test in production-like environment
3. Start small, increase blast radius
4. Automate experiments
5. Monitor and measure impact
6. Stop experiments if impact too severe

**Common Chaos Experiments:**
- Instance termination
- Network latency injection
- Disk failure simulation
- CPU throttling
- Memory pressure
- Service dependency failures
- Region/AZ failures

**Best Practices:**
- Start in non-production environments
- Use safety mechanisms (stop conditions)
- Start with small blast radius
- Automate experiments
- Monitor closely during experiments
- Document and learn from results

---

## Auto-Remediation Pipelines

### Alert → Trigger Lambda → Fix

**Auto-Remediation:**
- Automatically fix issues when detected
- Reduce mean time to resolution (MTTR)
- Reduce on-call burden
- Common fixes:
  - Restart failed services
  - Scale up/down based on metrics
  - Clear caches
  - Rotate credentials
  - Drain unhealthy instances

**Pipeline Components:**
1. **Monitoring:** Detect issues (CloudWatch, monitoring)
2. **Alert:** Trigger on threshold (CloudWatch Alarm)
3. **Action:** Execute remediation (Lambda, Systems Manager)
4. **Verification:** Confirm fix (monitoring)
5. **Notification:** Alert team (SNS, PagerDuty)

**Example: Auto-Scaling Remediation:**
- Alert: High CPU utilization
- Action: Scale out (increase instances)
- Verification: CPU returns to normal
- Notification: Team notified

**Example: Service Restart:**
- Alert: Health check failures
- Action: Restart service (Systems Manager, Lambda)
- Verification: Health checks pass
- Notification: Team notified

**Best Practices:**
- Start with safe, reversible actions
- Add manual approval for critical actions
- Test remediation scripts thoroughly
- Monitor remediation success rate
- Have rollback procedures
- Document all auto-remediation actions

**Use Cases:**
- Auto-scaling
- Service restarts
- Cache clearing
- Credential rotation
- Instance replacement
- Traffic shifting

---

## Monitoring & Logging Best Practices

1. **Comprehensive Monitoring:**
   - Monitor infrastructure, applications, and business metrics
   - Use the three pillars (metrics, logs, traces)
   - Set up dashboards and alerts

2. **Structured Logging:**
   - Use JSON format
   - Include context (request ID, user ID)
   - Set appropriate log levels
   - Don't log sensitive information

3. **Effective Alerting:**
   - Set meaningful thresholds
   - Avoid alert fatigue
   - Use alert severity levels
   - Test alerts regularly

4. **Cost Optimization:**
   - Use sampling for high-volume metrics/logs
   - Archive old logs to cheaper storage
   - Monitor monitoring costs
   - Use appropriate retention periods

5. **Security:**
   - Monitor security events
   - Log access and authentication
   - Alert on suspicious activity
   - Export security logs to SIEM

6. **Performance:**
   - Monitor latency (P50, P95, P99)
   - Track error rates
   - Monitor resource utilization
   - Set SLOs and monitor SLIs

7. **Distributed Systems:**
   - Use distributed tracing
   - Track request flows
   - Identify bottlenecks
   - Monitor service dependencies
