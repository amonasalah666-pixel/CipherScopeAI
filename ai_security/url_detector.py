import re
from urllib.parse import urlparse


# =====================================
# URL Feature Extraction
# =====================================

def extract_url_features(url):

    parsed = urlparse(url if "://" in url else "http://" + url)

    hostname = parsed.netloc.lower()
    path = parsed.path.lower()

    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_underscores": url.count("_"),
        "num_digits": sum(char.isdigit() for char in url),
        "num_special_chars": sum(
            char in "@?=&%$#" for char in url
        ),
        "has_https": int(parsed.scheme == "https"),
        "has_ip": int(bool(re.match(r"^\d{1,3}(\.\d{1,3}){3}$", hostname))),
        "has_at_symbol": int("@" in url),
        "has_suspicious_words": int(
            any(
                word in url.lower()
                for word in [
                    "login",
                    "verify",
                    "update",
                    "secure",
                    "account",
                    "banking",
                    "password",
                    "signin"
                ]
            )
        ),
        "has_shortener": int(
            any(
                shortener in hostname
                for shortener in [
                    "bit.ly",
                    "tinyurl.com",
                    "t.co",
                    "is.gd",
                    "ow.ly"
                ]
            )
        )
    }

    return features


# =====================================
# Rule-Based URL Analysis
# =====================================

def analyze_url(url):

    if not url or not url.strip():
        raise ValueError("Please enter a URL.")

    features = extract_url_features(url)

    risk_score = 0
    reasons = []

    if features["has_ip"]:
        risk_score += 25
        reasons.append("URL uses an IP address instead of a domain.")

    if features["has_at_symbol"]:
        risk_score += 20
        reasons.append("URL contains an @ symbol.")

    if features["has_shortener"]:
        risk_score += 15
        reasons.append("URL uses a shortened link.")

    if features["has_suspicious_words"]:
        risk_score += 15
        reasons.append("URL contains suspicious keywords.")

    if features["url_length"] > 75:
        risk_score += 10
        reasons.append("URL is unusually long.")

    if features["num_hyphens"] > 3:
        risk_score += 10
        reasons.append("URL contains many hyphens.")

    if not features["has_https"]:
        risk_score += 10
        reasons.append("URL does not use HTTPS.")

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
        "features": features
    }