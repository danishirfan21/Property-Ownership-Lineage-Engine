# Deployment Guide - Property Ownership Lineage Engine

This guide covers deployment strategies for production environments.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Environment Configuration](#environment-configuration)
3. [Docker Deployment](#docker-deployment)
4. [Cloud Deployment](#cloud-deployment)
5. [Security Hardening](#security-hardening)
6. [Performance Tuning](#performance-tuning)
7. [Monitoring & Logging](#monitoring--logging)
8. [Backup & Recovery](#backup--recovery)

---

## Prerequisites

### Required Services

- **Neo4j 5.16+** (Enterprise recommended for production)
- **Python 3.11+**
- **Docker & Docker Compose** (for containerized deployment)
- **Reverse Proxy** (Nginx or Traefik)
- **SSL Certificates** (Let's Encrypt or commercial)

### Recommended Infrastructure

- **Compute**: 4 vCPU, 16GB RAM minimum
- **Storage**: SSD-backed storage, 100GB+ for database
- **Network**: Low-latency connection to Neo4j

---

## Environment Configuration

### Production .env

```env
# Neo4j
NEO4J_URI=bolt://neo4j-production:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=${SECRET_NEO4J_PASSWORD}  # Use secrets manager
NEO4J_DATABASE=neo4j

# FastAPI
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=false
LOG_LEVEL=WARNING
DEBUG=false

# Security
ALLOWED_ORIGINS=https://yourdomain.com,https://api.yourdomain.com
SECRET_KEY=${SECRET_API_KEY}  # For JWT if implemented

# Performance
DEFAULT_QUERY_LIMIT=100
MAX_QUERY_LIMIT=1000
NEO4J_MAX_CONNECTION_POOL_SIZE=100
NEO4J_CONNECTION_TIMEOUT=30
```

### Secrets Management

Use one of:
- **AWS Secrets Manager**
- **HashiCorp Vault**
- **Azure Key Vault**
- **Google Secret Manager**

Example with AWS:
```bash
aws secretsmanager get-secret-value --secret-id neo4j-password --query SecretString --output text
```

---

## Docker Deployment

### Production docker-compose.yml

```yaml
version: '3.8'

services:
  neo4j:
    image: neo4j:5.16.0-enterprise
    container_name: lineage-neo4j-prod
    ports:
      - "127.0.0.1:7474:7474"  # Only expose locally
      - "127.0.0.1:7687:7687"
    environment:
      - NEO4J_AUTH=neo4j/${NEO4J_PASSWORD}
      - NEO4J_ACCEPT_LICENSE_AGREEMENT=yes
      - NEO4J_PLUGINS=["apoc"]
      - NEO4J_dbms_memory_heap_initial__size=2G
      - NEO4J_dbms_memory_heap_max__size=4G
      - NEO4J_dbms_memory_pagecache_size=2G
      - NEO4J_dbms_security_procedures_unrestricted=apoc.*
      - NEO4J_dbms_backup_enabled=true
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs
      - neo4j_backups:/backups
    networks:
      - internal
    restart: always
    healthcheck:
      test: ["CMD-SHELL", "cypher-shell -u neo4j -p ${NEO4J_PASSWORD} 'RETURN 1'"]
      interval: 30s
      timeout: 10s
      retries: 3

  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: lineage-api-prod
    ports:
      - "127.0.0.1:8000:8000"  # Only expose locally
    environment:
      - NEO4J_URI=bolt://neo4j:7687
      - NEO4J_USER=neo4j
      - NEO4J_PASSWORD=${NEO4J_PASSWORD}
      - DEBUG=false
      - LOG_LEVEL=WARNING
    depends_on:
      neo4j:
        condition: service_healthy
    networks:
      - internal
    restart: always
    healthcheck:
      test: ["CMD-SHELL", "curl -f http://localhost:8000/health || exit 1"]
      interval: 30s
      timeout: 10s
      retries: 3

  nginx:
    image: nginx:alpine
    container_name: lineage-nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/ssl:/etc/nginx/ssl:ro
      - ./nginx/logs:/var/log/nginx
    depends_on:
      - api
    networks:
      - internal
    restart: always

networks:
  internal:
    driver: bridge

volumes:
  neo4j_data:
    driver: local
    driver_opts:
      type: none
      o: bind
      device: /data/neo4j
  neo4j_logs:
  neo4j_backups:
```

### Nginx Configuration

Create `nginx/nginx.conf`:

```nginx
events {
    worker_connections 1024;
}

http {
    upstream api {
        server api:8000;
    }

    server {
        listen 80;
        server_name api.yourdomain.com;
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name api.yourdomain.com;

        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;

        # Security headers
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header X-XSS-Protection "1; mode=block" always;

        # Rate limiting
        limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
        limit_req zone=api_limit burst=20 nodelay;

        location / {
            proxy_pass http://api;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Health check endpoint
        location /health {
            proxy_pass http://api/health;
            access_log off;
        }
    }
}
```

---

## Cloud Deployment

### AWS Deployment

#### Using ECS Fargate

1. **Push Docker image to ECR**:
```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account>.dkr.ecr.us-east-1.amazonaws.com
docker build -t lineage-api .
docker tag lineage-api:latest <account>.dkr.ecr.us-east-1.amazonaws.com/lineage-api:latest
docker push <account>.dkr.ecr.us-east-1.amazonaws.com/lineage-api:latest
```

2. **Create ECS Task Definition** (see `aws/task-definition.json`)

3. **Deploy Neo4j on EC2** or use **Neo4j Aura** (managed service)

4. **Configure Application Load Balancer** with SSL termination

#### Using Lambda + API Gateway

For serverless approach:
- Use **AWS Lambda** with FastAPI via **Mangum**
- **Neo4j Aura** for managed database
- **API Gateway** for routing
- **CloudWatch** for logging

### Google Cloud Platform

#### Using Cloud Run

```bash
# Build and push
gcloud builds submit --tag gcr.io/PROJECT_ID/lineage-api

# Deploy
gcloud run deploy lineage-api \
  --image gcr.io/PROJECT_ID/lineage-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

#### Using GKE (Kubernetes)

See `k8s/` directory for manifests.

### Azure

#### Using App Service

```bash
# Create App Service
az webapp create --resource-group myResourceGroup --plan myAppServicePlan --name lineage-api --deployment-container-image-name myregistry.azurecr.io/lineage-api:latest
```

---

## Security Hardening

### 1. Authentication & Authorization

Add JWT authentication to FastAPI:

```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import JWTError, jwt

security = HTTPBearer()

async def verify_token(token: str = Depends(security)):
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=["HS256"])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### 2. Encrypt Sensitive Data

```python
from cryptography.fernet import Fernet

def encrypt_sensitive_field(value: str, key: bytes) -> str:
    f = Fernet(key)
    return f.encrypt(value.encode()).decode()
```

### 3. Network Security

- **Firewall**: Only expose necessary ports
- **VPC**: Isolate database in private subnet
- **Security Groups**: Restrict access by IP
- **VPN**: Require VPN for database access

### 4. Database Security

Neo4j configuration:
```
dbms.security.auth_enabled=true
dbms.ssl.policy.bolt.enabled=true
dbms.connector.bolt.tls_level=REQUIRED
```

### 5. API Security

- Rate limiting (Nginx or FastAPI middleware)
- Input validation (Pydantic)
- CORS restrictions
- API key authentication
- Request size limits

---

## Performance Tuning

### Neo4j Tuning

```properties
# Memory (16GB server)
dbms.memory.heap.initial_size=4G
dbms.memory.heap.max_size=8G
dbms.memory.pagecache.size=4G

# Query tuning
dbms.query.cache_size=1000
cypher.min_replan_interval=10s

# Connection pool
dbms.connector.bolt.thread_pool_min_size=5
dbms.connector.bolt.thread_pool_max_size=400
```

### FastAPI Tuning

```python
# Use uvicorn workers
uvicorn app.main:app --workers 4 --host 0.0.0.0 --port 8000

# Or Gunicorn with uvicorn workers
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### Caching

Add Redis for query caching:

```python
import redis
from functools import lru_cache

redis_client = redis.Redis(host='localhost', port=6379, db=0)

@lru_cache(maxsize=1000)
async def get_cached_lineage(property_id: str):
    cached = redis_client.get(f"lineage:{property_id}")
    if cached:
        return json.loads(cached)

    # Query database
    result = await query_database(property_id)

    # Cache for 5 minutes
    redis_client.setex(f"lineage:{property_id}", 300, json.dumps(result))
    return result
```

---

## Monitoring & Logging

### Prometheus Metrics

Add Prometheus exporter:

```python
from prometheus_client import Counter, Histogram
from prometheus_fastapi_instrumentator import Instrumentator

# Add to main.py
Instrumentator().instrument(app).expose(app)
```

### Structured Logging

Already configured in `app/main.py` with JSON logging.

Send logs to:
- **CloudWatch** (AWS)
- **Stackdriver** (GCP)
- **ELK Stack** (Elasticsearch + Logstash + Kibana)
- **Datadog**

### Monitoring Stack

```yaml
# docker-compose.monitoring.yml
services:
  prometheus:
    image: prom/prometheus
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - "9090:9090"

  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
```

---

## Backup & Recovery

### Neo4j Backup

#### Online Backup (Enterprise)

```bash
# Daily backup script
#!/bin/bash
DATE=$(date +%Y%m%d)
neo4j-admin backup \
  --from=bolt://localhost:7687 \
  --backup-dir=/backups \
  --name=backup-$DATE \
  --database=neo4j
```

#### Snapshot Backup (Community)

```bash
# Stop Neo4j
systemctl stop neo4j

# Backup data directory
tar -czf /backups/neo4j-$DATE.tar.gz /var/lib/neo4j/data

# Start Neo4j
systemctl start neo4j
```

### Automated Backups

Set up cron job:
```cron
# Daily at 2 AM
0 2 * * * /usr/local/bin/neo4j-backup.sh
```

### Recovery

```bash
# Restore from backup
neo4j-admin restore \
  --from=/backups/backup-20241130 \
  --database=neo4j \
  --force
```

---

## Scaling Strategy

### Horizontal Scaling

1. **Multiple API instances** behind load balancer
2. **Neo4j Causal Cluster** (Enterprise)
3. **Read replicas** for query distribution

### Vertical Scaling

1. Increase server resources
2. Optimize Neo4j memory settings
3. SSD storage for better I/O

---

## Maintenance

### Regular Tasks

- **Daily**: Monitor logs and metrics
- **Weekly**: Review performance metrics
- **Monthly**: Security updates, dependency updates
- **Quarterly**: Capacity planning, schema optimization

### Update Strategy

1. Test updates in staging
2. Backup before updates
3. Rolling updates with zero downtime
4. Monitor after deployment

---

## Troubleshooting

### Common Issues

**Neo4j out of memory**:
- Increase heap size
- Add indexes
- Optimize queries

**API slow responses**:
- Check database indexes
- Profile slow queries
- Add caching layer

**Connection pool exhausted**:
- Increase pool size
- Check for connection leaks
- Monitor active connections

---

## Checklist

Before going to production:

- [ ] Environment variables configured
- [ ] Secrets managed securely
- [ ] SSL/TLS certificates installed
- [ ] Authentication implemented
- [ ] Rate limiting configured
- [ ] Backups automated
- [ ] Monitoring enabled
- [ ] Logging configured
- [ ] Load testing completed
- [ ] Documentation updated
- [ ] Incident response plan ready

---

**End of Deployment Guide**
