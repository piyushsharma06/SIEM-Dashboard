import re
import random
from datetime import datetime, timedelta


# Risk keywords for threat detection
THREAT_KEYWORDS = {
    "critical": ["sql injection", "xss", "remote code execution", "privilege escalation", "rootkit"],
    "high":     ["failed login", "brute force", "unauthorized access", "port scan", "malware"],
    "medium":   ["multiple attempts", "suspicious", "anomaly", "unusual", "forbidden"],
    "low":      ["warning", "deprecated", "slow response", "timeout"],
}

LOG_TYPES = ["AUTH", "FIREWALL", "SYSTEM", "NETWORK", "APPLICATION"]

SAMPLE_MESSAGES = [
    ("Failed login attempt for user admin from 192.168.1.105", "high"),
    ("SQL injection attempt detected on /api/users", "critical"),
    ("Port scan detected from 10.0.0.44", "high"),
    ("User root logged in successfully", "low"),
    ("Firewall blocked outbound connection to 185.220.101.5:4444", "high"),
    ("Multiple failed SSH attempts from 203.0.113.99", "high"),
    ("XSS payload detected in request body", "critical"),
    ("New device connected to network: MAC 00:1A:2B:3C:4D:5E", "low"),
    ("CPU usage exceeded 90% threshold", "medium"),
    ("Unauthorized access attempt on /admin panel", "high"),
    ("System reboot initiated by user", "low"),
    ("Suspicious outbound traffic to unknown IP", "medium"),
    ("Brute force attack detected on SSH port 22", "critical"),
    ("Application error: NullPointerException in module auth", "medium"),
    ("User account locked after 5 failed attempts", "medium"),
    ("Privilege escalation attempt detected", "critical"),
    ("Normal user login from 192.168.1.10", "low"),
    ("Timeout on database connection", "low"),
    ("Malware signature detected in uploaded file", "critical"),
    ("Config file modified by unknown process", "high"),
]


def generate_sample_logs(count: int = 50) -> list:
    """Generate realistic fake log entries for demo."""
    logs = []
    now = datetime.now()
    for i in range(count):
        msg, severity = random.choice(SAMPLE_MESSAGES)
        timestamp = now - timedelta(minutes=random.randint(0, 1440))
        logs.append({
            "id": i + 1,
            "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "type": random.choice(LOG_TYPES),
            "source_ip": f"{random.randint(10,203)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}",
            "message": msg,
            "severity": severity,
        })
    logs.sort(key=lambda x: x["timestamp"], reverse=True)
    return logs


def parse_log_line(line: str) -> dict:
    """Parse a raw log line into structured format."""
    severity = "low"
    line_lower = line.lower()
    for level, keywords in THREAT_KEYWORDS.items():
        if any(kw in line_lower for kw in keywords):
            severity = level
            break

    ip_match = re.search(r'\b(\d{1,3}\.){3}\d{1,3}\b', line)
    source_ip = ip_match.group() if ip_match else "unknown"

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "type": "CUSTOM",
        "source_ip": source_ip,
        "message": line.strip(),
        "severity": severity,
    }
