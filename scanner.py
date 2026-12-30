import socket
import ssl
import urllib.request
from datetime import datetime

def check_vendor_security(domain: str):
    score = 100
    findings = []

    # 1. Check DNS Resolution
    try:
        ip = socket.gethostbyname(domain)
        findings.append(f"[PASS] Domain resolves to IP: {ip}")
    except socket.gaierror:
        return {"domain": domain, "trust_score": 0, "status": "CRITICAL", "findings": ["[FAIL] Domain unreachable"]}

    # 2. Check SSL/TLS Certificate & Expiry
    try:
        context = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                expiry_str = cert['notAfter']
                expiry_date = datetime.strptime(expiry_str, '%b %d %H:%M:%S %Y %Z')
                days_left = (expiry_date - datetime.utcnow()).days

                if days_left < 15:
                    score -= 25
                    findings.append(f"[WARN] SSL expires soon ({days_left} days left)")
                else:
                    findings.append(f"[PASS] Valid SSL Certificate ({days_left} days remaining)")
    except Exception:
        score -= 40
        findings.append("[FAIL] Missing or invalid SSL/TLS certificate")

    # 3. Check Critical HTTP Security Headers
    required_headers = [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Frame-Options",
        "X-Content-Type-Options"
    ]
    try:
        req = urllib.request.Request(f"https://{domain}", headers={"User-Agent": "RiskRadar-Scanner/1.0"})
        with urllib.request.urlopen(req, timeout=5) as response:
            headers = response.headers
            for h in required_headers:
                if h in headers:
                    findings.append(f"[PASS] Header present: {h}")
                else:
                    score -= 10
                    findings.append(f"[WARN] Missing security header: {h}")
    except Exception:
        score -= 15
        findings.append("[WARN] Could not inspect HTTP response headers")

    status = "LOW RISK" if score >= 80 else "MEDIUM RISK" if score >= 50 else "HIGH RISK"
    return {
        "domain": domain,
        "trust_score": max(score, 0),
        "status": status,
        "findings": findings
    }

if __name__ == "__main__":
    target = "example.com"
    report = check_vendor_security(target)
    print(f"\n=== RISK RADAR VENDOR PASSPORT: {report['domain']} ===")
    print(f"Trust Score : {report['trust_score']}/100 ({report['status']})")
    for item in report["findings"]:
        print(" -", item)
