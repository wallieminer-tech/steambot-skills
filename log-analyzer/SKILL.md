---
name: log-analyzer
description: AI-powered log analysis for servers and applications. Detect anomalies, find errors, and get actionable insights from your logs.
metadata:
  clawdbot:
    emoji: 📋
    os: [linux, darwin, win32]
    category: devops
    price: 15
    tags: [logs, analysis, monitoring, debugging, server]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Log Analyzer

AI-powered log analysis. Find problems before they become outages.

## Features

- 🔍 **Pattern Detection** - Find errors, warnings, anomalies
- 🤖 **AI Analysis** - Get root cause suggestions
- 📊 **Statistics** - Error rates, response times, trends
- 🔔 **Alerts** - Get notified of critical issues
- 📈 **Trends** - Track patterns over time
- 🔗 **Multi-Source** - Analyze logs from multiple files

## Supported Log Formats

- **Nginx** - Access logs, error logs
- **Apache** - Access logs, error logs
- **Systemd** - Journal logs
- **Docker** - Container logs
- **Application** - JSON, plain text
- **Custom** - Regex patterns

## Installation

```bash
# Copy to skills folder
cp -r log-analyzer ~/.openclaw/workspace/skills/

# Run
openclaw run log-analyzer --file /var/log/nginx/access.log
```

## Usage

### Basic Analysis

```bash
# Analyze a log file
openclaw run log-analyzer --file /var/log/nginx/access.log

# Output:
# 📋 Log Analysis Report
# 
# File: /var/log/nginx/access.log
# Lines: 1,234,567
# Time Range: 2024-01-15 to 2024-01-16
# 
# 🔍 Errors Found: 234 (0.02%)
# ⚠️ Warnings: 1,456 (0.12%)
# 
# Top Issues:
# 1. 502 Bad Gateway (45 times) - 23:00-01:00
#    💡 Suggestion: Check upstream server health
# 
# 2. Connection timeout (23 times) - Peak hours
#    💡 Suggestion: Increase timeout or add servers
# 
# 3. SSL handshake failed (12 times)
#    💡 Suggestion: Check certificate validity
```

### Pattern Search

```bash
# Search for specific patterns
openclaw run log-analyzer --file /var/log/nginx/error.log --pattern "upstream"

# Output:
# 🔍 Pattern: "upstream"
# Found: 67 matches
# 
# Recent occurrences:
# 2024-01-16 00:23:45 - upstream timed out (110: Connection timed out)
# 2024-01-16 00:23:47 - upstream timed out (110: Connection timed out)
# 
# 💡 Recommendation: Check upstream server status
```

### Time Range

```bash
# Analyze specific time range
openclaw run log-analyzer --file /var/log/nginx/access.log --from "2024-01-15 00:00" --to "2024-01-15 23:59"
```

### Multi-File Analysis

```bash
# Analyze multiple log files
openclaw run log-analyzer --files /var/log/nginx/*.log --compare

# Output:
# 📊 Multi-File Comparison
# 
# File | Errors | Warnings | Size
# -----|--------|----------|------
# access.log | 234 | 1,456 | 1.2 GB
# error.log | 567 | 23 | 450 MB
# 
# Correlation found:
# - Error spikes in access.log match entries in error.log
# - 78% of errors occur during traffic peaks
```

### Real-time Monitoring

```bash
# Monitor logs in real-time
openclaw run log-analyzer --file /var/log/nginx/access.log --tail

# Output:
# 📋 Live Log Monitor
# 
# [00:23:45] 200 GET /api/users 45ms
# [00:23:46] 200 GET /api/users 32ms
# [00:23:47] 502 GET /api/data ⚠️
# [00:23:48] 200 POST /api/login 120ms
# 
# ⚠️ Alert: 5xx errors increased by 200% in last 5 minutes
```

## Configuration

Edit `config.json`:

```json
{
  "log_files": [
    "/var/log/nginx/access.log",
    "/var/log/nginx/error.log",
    "/var/log/docker/containers/*.log"
  ],
  "patterns": {
    "error": ["error", "ERROR", "failed", "Failed", "5\\d{2}"],
    "warning": ["warning", "WARN", "4\\d{2}"],
    "critical": ["critical", "CRITICAL", "panic"]
  },
  "alerts": {
    "error_rate": 5,
    "response_time": 1000,
    "consecutive_errors": 10
  },
  "telegram_chat": "YOUR_CHAT_ID"
}
```

## AI Analysis

```python
from log_analyzer import LogAnalyzer

analyzer = LogAnalyzer()

# Analyze log file
report = analyzer.analyze("/var/log/nginx/access.log")

# Get AI insights
insights = analyzer.get_insights(report)

# Find patterns
patterns = analyzer.find_patterns(report)

# Get recommendations
recommendations = analyzer.recommend(report)
```

## Output Format

### Error Detection
```
🔴 Critical Errors (12)
├── SSL handshake failed (5)
│   └── Check: Certificate expiry
├── Connection refused (4)
│   └── Check: Service status
└── Out of memory (3)
    └── Check: Increase memory limit
```

### Statistics
```
📊 Statistics
├── Total Requests: 1,234,567
├── Success Rate: 99.98%
├── Avg Response: 45ms
├── P99 Response: 234ms
└── Error Rate: 0.02%
```

### Trends
```
📈 Weekly Trends
├── Traffic: +15% vs last week
├── Errors: -23% vs last week
└── Response Time: +5ms vs last week
```

## Pricing

- **Free:** Basic analysis, 1 file
- **Pro ($15):** Multi-file, AI insights, real-time
- **Enterprise ($50):** API access, custom patterns

---

**Find problems before they find you.** 📋