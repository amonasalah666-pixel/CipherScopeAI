import ipaddress

from ai_security.url_features import (
    SUSPICIOUS_EXTENSIONS,
    get_domain_warnings,
    get_registered_domain,
    parse_http_url,
)


SHORTENER_DOMAINS = {
    "bit.ly",
    "is.gd",
    "ow.ly",
    "t.co",
    "tinyurl.com",
}


def analyze_url(url):
    parsed, hostname = parse_http_url(url)
    warnings = get_domain_warnings(hostname)
    reasons = list(warnings)
    risk_score = 0

    try:
        ipaddress.ip_address(hostname)
        risk_score += 30
        reasons.append("URL uses an IP address instead of a registered domain.")
    except ValueError:
        pass

    if parsed.username is not None or parsed.password is not None:
        risk_score += 40
        reasons.append("URL contains embedded user credentials.")

    if any(label.startswith("xn--") for label in hostname.split(".")):
        risk_score += 60

    if any(
        "registered under " in warning or "resembles a known brand" in warning
        for warning in warnings
    ):
        risk_score += 70

    if get_registered_domain(hostname) in SHORTENER_DOMAINS:
        risk_score += 25
        reasons.append("URL uses a public link-shortening service.")

    if parsed.scheme.lower() != "https":
        risk_score += 10
        reasons.append("URL does not use HTTPS.")

    if len(url) > 100:
        risk_score += 10
        reasons.append("URL is unusually long.")

    if any(parsed.path.lower().endswith(ext) for ext in SUSPICIOUS_EXTENSIONS):
        risk_score += 20
        reasons.append("URL points to a potentially executable file.")

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        label = "High Risk"
    elif risk_score >= 25:
        label = "Suspicious"
    else:
        label = "Low Risk"

    return {
        "label": label,
        "risk_score": risk_score,
        "reasons": reasons,
        "registered_domain": get_registered_domain(hostname),
    }
