from collections import Counter


def analyze_logs(logs: list) -> dict:
    """Analyze logs and return threat summary."""
    severity_counts = Counter(log["severity"] for log in logs)
    type_counts = Counter(log["type"] for log in logs)
    ip_counts = Counter(log["source_ip"] for log in logs)

    # Top threatening IPs (appear most in high/critical logs)
    threat_ips = [
        log["source_ip"] for log in logs
        if log["severity"] in ("high", "critical")
    ]
    top_threat_ips = Counter(threat_ips).most_common(5)

    # Recent alerts (last 10 high/critical)
    alerts = [
        log for log in logs
        if log["severity"] in ("high", "critical")
    ][:10]

    return {
        "total_logs": len(logs),
        "severity_counts": {
            "critical": severity_counts.get("critical", 0),
            "high":     severity_counts.get("high", 0),
            "medium":   severity_counts.get("medium", 0),
            "low":      severity_counts.get("low", 0),
        },
        "log_type_counts": dict(type_counts),
        "top_threat_ips": [{"ip": ip, "count": cnt} for ip, cnt in top_threat_ips],
        "recent_alerts": alerts,
    }
