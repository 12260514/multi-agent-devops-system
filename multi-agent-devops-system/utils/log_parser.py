import re

def parse_logs(log_path, alert_rules):
    """解析日志文件，提取异常信息"""
    anomalies = []
    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            for rule in alert_rules:
                if re.search(rule, line, re.IGNORECASE):
                    anomalies.append(line.strip())
    return anomalies