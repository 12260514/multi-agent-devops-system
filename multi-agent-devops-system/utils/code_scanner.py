import subprocess

def scan_security_issues(scan_dir):
    """使用Bandit扫描代码安全漏洞"""
    result = subprocess.run(
        ["bandit", "-r", scan_dir, "-f", "json"],
        capture_output=True, text=True
    )
    return result.stdout