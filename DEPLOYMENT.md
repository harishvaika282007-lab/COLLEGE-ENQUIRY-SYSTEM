# 📦 Deployment Guide - SECE AI Chatbot

Production-ready deployment options for the AI Chatbot system.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Deployment](#local-deployment)
3. [Server Deployment](#server-deployment)
4. [Docker Deployment](#docker-deployment)
5. [Cloud Deployment](#cloud-deployment)
6. [SSL/HTTPS Setup](#ssl-https-setup)
7. [Monitoring & Maintenance](#monitoring--maintenance)

---

## Prerequisites

- Python 3.8+
- pip package manager
- Virtual environment (recommended)
- Git (for version control)
- Basic Linux/Windows/Mac terminal knowledge

---

## Local Deployment

### Development Server

```bash
# Navigate to project
cd "student enquiry system 2"

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
cd backend
python app.py
```

Access at: `http://localhost:5000`

### Production Server (Gunicorn)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn (4 workers, port 8000)
gunicorn -w 4 -b 0.0.0.0:8000 app:app

# Or with configuration file
gunicorn -c gunicorn_config.py app:app
```

**gunicorn_config.py**:
```python
import os
import multiprocessing

bind = "0.0.0.0:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
max_requests = 1000
max_requests_jitter = 50
timeout = 30
keepalive = 2
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'
accesslog = "logs/access.log"
errorlog = "logs/error.log"
loglevel = "info"
```

---

## Server Deployment

### Linux Server (Ubuntu/Debian)

#### 1. Initial Setup

```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install Python and pip
sudo apt-get install python3 python3-pip python3-venv -y

# Install system dependencies
sudo apt-get install build-essential libssl-dev libffi-dev -y

# Create app directory
sudo mkdir -p /var/www/sece-chatbot
cd /var/www/sece-chatbot

# Clone repository
sudo git clone <repo-url> .
# Or copy files manually

# Set permissions
sudo chown -R $USER:$USER /var/www/sece-chatbot
```

#### 2. Virtual Environment & Dependencies

```bash
cd /var/www/sece-chatbot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn
```

#### 3. Systemd Service File

Create `/etc/systemd/system/sece-chatbot.service`:

```ini
[Unit]
Description=SECE AI Chatbot
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/sece-chatbot
ExecStart=/var/www/sece-chatbot/venv/bin/gunicorn \
    --workers 4 \
    --bind 127.0.0.1:8000 \
    --timeout 30 \
    --access-logfile /var/log/sece-chatbot/access.log \
    --error-logfile /var/log/sece-chatbot/error.log \
    backend.app:app

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### 4. Nginx Configuration

Create `/etc/nginx/sites-available/sece-chatbot`:

```nginx
upstream sece_chatbot {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com www.your-domain.com;

    # SSL certificates (use Certbot for Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Logging
    access_log /var/log/nginx/sece-chatbot-access.log;
    error_log /var/log/nginx/sece-chatbot-error.log;

    # Main location
    location / {
        proxy_pass http://sece_chatbot;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;

        # Timeout settings
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Static files caching
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

#### 5. Enable and Start Services

```bash
# Enable Nginx site
sudo ln -s /etc/nginx/sites-available/sece-chatbot /etc/nginx/sites-enabled/

# Test Nginx configuration
sudo nginx -t

# Start services
sudo systemctl enable nginx
sudo systemctl start nginx
sudo systemctl enable sece-chatbot
sudo systemctl start sece-chatbot

# Check status
sudo systemctl status sece-chatbot
```

---

## Docker Deployment

### Create Docker Image

Create `Dockerfile`:

```dockerfile
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 5000

# Set environment variables
ENV FLASK_APP=backend/app.py
ENV FLASK_ENV=production

# Run application
CMD ["python", "-m", "gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "backend.app:app"]
```

### Build and Run

```bash
# Build image
docker build -t sece-chatbot:latest .

# Run container
docker run -d -p 5000:5000 --name sece-chatbot sece-chatbot:latest

# Check logs
docker logs sece-chatbot

# Stop container
docker stop sece-chatbot
```

### Docker Compose (Recommended)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  chatbot:
    build: .
    container_name: sece-chatbot
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - PYTHONUNBUFFERED=1
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    restart: unless-stopped
    networks:
      - sece-network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/api/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    container_name: sece-nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - chatbot
    networks:
      - sece-network
    restart: unless-stopped

networks:
  sece-network:
    driver: bridge
```

Run with Docker Compose:

```bash
docker-compose up -d
docker-compose logs -f
```

---

## Cloud Deployment

### Heroku

1. **Create Procfile**:
```
web: cd backend && gunicorn app:app
```

2. **Deploy**:
```bash
heroku create sece-chatbot
git push heroku main
heroku open
```

### AWS (Elastic Beanstalk)

```bash
# Install EB CLI
pip install awsebcli

# Initialize EB app
eb init -p python-3.9 sece-chatbot

# Create environment and deploy
eb create sece-chatbot-env
eb deploy
```

### Google Cloud Run

```bash
# Build and deploy
gcloud run deploy sece-chatbot \
    --source . \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated
```

### Azure App Service

```bash
az login
az group create --name sece-rg --location eastus
az appservice plan create --name sece-plan --resource-group sece-rg --sku F1 --is-linux
az webapp create --resource-group sece-rg --plan sece-plan --name sece-chatbot --runtime "python|3.9"
```

---

## SSL/HTTPS Setup

### Let's Encrypt (Free)

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx -y

# Generate certificate
sudo certbot certonly --nginx -d your-domain.com -d www.your-domain.com

# Auto-renewal
sudo certbot renew --dry-run
```

### Self-Signed Certificate (Testing)

```bash
# Generate certificate
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365

# Use in Gunicorn
gunicorn --certfile=cert.pem --keyfile=key.pem --bind 0.0.0.0:443 app:app
```

---

## Monitoring & Maintenance

### Monitoring Tools

```bash
# Install monitoring tools
pip install prometheus-client
pip install flask-swagger-ui

# System monitoring
sudo apt-get install htop iotop nethogs -y
```

### Log Rotation

Create `/etc/logrotate.d/sece-chatbot`:

```
/var/log/sece-chatbot/*.log {
    daily
    rotate 7
    compress
    delaycompress
    notifempty
    create 0640 www-data www-data
    sharedscripts
}
```

### Backup Strategy

```bash
# Backup script
#!/bin/bash
BACKUP_DIR="/backups/sece-chatbot"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/chatbot_$DATE.tar.gz /var/www/sece-chatbot/

# Cron job: 0 2 * * * /path/to/backup.sh
```

### Health Monitoring

```bash
# Check service status
sudo systemctl status sece-chatbot

# View logs
sudo journalctl -u sece-chatbot -f

# Check disk usage
df -h

# Monitor processes
top -p $(pgrep -f gunicorn)
```

---

## Performance Optimization

### Caching

```python
# In app.py
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/faq')
@cache.cached(timeout=3600)
def get_all_faqs():
    # ...
```

### Database Connection Pooling

```python
# When upgrading to SQL database
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20
)
```

### CDN Setup

- Upload static files to CloudFlare or AWS CloudFront
- Update frontend to use CDN URLs
- Set cache headers appropriately

---

## Security Checklist

- [ ] HTTPS/SSL enabled
- [ ] Regular security updates
- [ ] Rate limiting configured
- [ ] Input validation implemented
- [ ] SQL injection prevention (when using DB)
- [ ] CORS properly configured
- [ ] Secrets management setup
- [ ] Firewall rules configured
- [ ] Regular backups scheduled
- [ ] Monitoring and alerting active

---

## Troubleshooting

### High CPU Usage

```bash
# Identify process
ps aux | grep gunicorn

# Check number of workers
# Reduce workers in gunicorn config
# Default: CPU_COUNT * 2 + 1
```

### Memory Issues

```bash
# Check memory
free -h

# Monitor process
watch -n 1 ps aux | grep python
```

### Connection Refused

```bash
# Check if service is running
sudo systemctl status sece-chatbot

# Check port binding
sudo netstat -tlnp | grep gunicorn
```

---

**For more help, refer to README.md or contact: admissions@sece.edu.in**
