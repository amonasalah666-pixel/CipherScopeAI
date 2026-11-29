
import math
import re
import ipaddress
from collections import Counter
from urllib.parse import urlsplit, parse_qsl

import tldextract


# Use the bundled Public Suffix List snapshot.
# This avoids downloading data during URL analysis.
extract_domain = tldextract.TLDExtract(suffix_list_urls=())


SUSPICIOUS_EXTENSIONS = {
    ".exe", ".scr", ".bat", ".cmd",
    ".js", ".vbs", ".msi", ".jar"
}


def calculate_entropy(value):
    """Calculate Shannon entropy of a string."""

    if not value:
        return 0.0

    counts = Counter(value)
    length = len(value)

    entropy = 0.0

    for count in counts.values():
        probability = count / length
        entropy -= probability * math.log2(probability)

    return entropy


def extract_url_features(url):
    """
    Extract numerical features directly from a URL.

    These features are used by both model training
    and real-time URL prediction.
    """

    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please enter a valid URL.")

    url = url.strip()

    # Add a default scheme when the user omits it.
    normalized_url = (
        url if "://" in url else "http://" + url
    )

    try:
        parsed = urlsplit(normalized_url)
        hostname = (parsed.hostname or "").lower()

        if not hostname:
            raise ValueError("URL must contain a valid hostname.")

        # Identify IP addresses safely.
        try:
            ipaddress.ip_address(hostname)
            has_ip_address = 1
        except ValueError:
            has_ip_address = 0

        # Extract registered domain information.
        extracted = extract_domain(hostname)

        # Count subdomains.
        subdomain_count = (
            len(extracted.subdomain.split("."))
            if extracted.subdomain else 0
        )

        # Count query parameters.
        query_param_count = len(
            parse_qsl(parsed.query, keep_blank_values=True)
        )

        # Detect suspicious file extensions.
        path = parsed.path.lower()

        suspicious_file_extension = int(
            any(path.endswith(ext) for ext in SUSPICIOUS_EXTENSIONS)
        )

        # Count alphanumeric tokens.
        tokens = re.findall(r"[a-zA-Z0-9]+", url)

        # Calculate numeric character percentage.
        digit_count = sum(char.isdigit() for char in url)

        features = {
            "url_length": len(url),
            "has_ip_address": has_ip_address,
            "dot_count": hostname.count("."),
            "https_flag": int(parsed.scheme.lower() == "https"),
            "url_entropy": calculate_entropy(url),
            "token_count": len(tokens),
            "subdomain_count": subdomain_count,
            "query_param_count": query_param_count,
            "tld_length": len(extracted.suffix),
            "path_length": len(parsed.path),
            "has_hyphen_in_domain": int("-" in hostname),
            "number_of_digits": digit_count,
            "suspicious_file_extension": suspicious_file_extension,
            "domain_name_length": len(extracted.domain),
            "percentage_numeric_chars": (
                digit_count / len(url) * 100
            )
        }

        return features

    except ValueError:
        raise
    except Exception as error:
        raise ValueError(
            f"Could not analyze URL: {error}"
        ) from error
