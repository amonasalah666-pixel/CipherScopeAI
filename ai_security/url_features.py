
import math
import re
import ipaddress
from collections import Counter
from urllib.parse import urlsplit, parse_qsl

import tldextract


# Use the bundled Public Suffix List snapshot.
# This avoids downloading data during URL analysis.
extract_domain = tldextract.TLDExtract(suffix_list_urls=())

KNOWN_BRANDS = {
    "adobe", "amazon", "apple", "facebook", "github", "google",
    "instagram", "linkedin", "microsoft", "netflix", "paypal",
    "reddit", "wikipedia", "yahoo", "youtube",
}

RECOGNIZED_PROVIDER_DOMAINS = {
    "amazon.com", "apple.com", "cloudflare.com", "github.com",
    "google.com", "linkedin.com", "microsoft.com", "mozilla.org",
    "netflix.com", "paypal.com", "reddit.com", "wikipedia.org",
    "yahoo.com", "youtube.com",
}


SUSPICIOUS_EXTENSIONS = {
    ".exe", ".scr", ".bat", ".cmd",
    ".js", ".vbs", ".msi", ".jar"
}


def parse_http_url(url):
    """Validate an HTTP(S) URL and return its parsed form and ASCII hostname."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please enter a valid HTTP or HTTPS URL.")

    url = url.strip()
    if any(character.isspace() or ord(character) < 32 for character in url):
        raise ValueError("The URL cannot contain spaces or control characters.")

    if re.match(r"^https?://", url, re.IGNORECASE):
        parsed = urlsplit(url)
    else:
        has_port = re.match(r"^[^/?#]+:\d+(?:[/?#]|$)", url) is not None
        has_scheme = re.match(r"^[a-z][a-z0-9+.-]*:", url, re.IGNORECASE)
        if has_scheme and not has_port:
            if has_scheme.group(0)[:-1].lower() in {"http", "https"}:
                raise ValueError("Enter a complete HTTP or HTTPS URL.")
            raise ValueError("Only HTTP and HTTPS URLs can be analyzed.")
        parsed = urlsplit("https://" + url)

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("The URL must contain a valid hostname.")

    try:
        parsed.port
        ascii_hostname = hostname.rstrip(".").encode("idna").decode("ascii").lower()
        ipaddress.ip_address(ascii_hostname)
        is_ip_address = True
    except ValueError as error:
        if "port" in str(error).lower():
            raise ValueError("The URL contains an invalid port.") from error
        try:
            ascii_hostname = hostname.rstrip(".").encode("idna").decode("ascii").lower()
        except UnicodeError as idna_error:
            raise ValueError("The URL contains an invalid hostname.") from idna_error
        is_ip_address = False

    if not ascii_hostname or len(ascii_hostname) > 253:
        raise ValueError("The URL contains an invalid hostname.")

    if not is_ip_address:
        labels = ascii_hostname.split(".")
        if any(
            not label
            or len(label) > 63
            or re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?", label) is None
            for label in labels
        ):
            raise ValueError("The URL contains an invalid hostname.")

    return parsed, ascii_hostname


def get_registered_domain(hostname):
    extracted = extract_domain(hostname)
    if extracted.domain and extracted.suffix:
        return f"{extracted.domain}.{extracted.suffix}".lower()
    return hostname.lower()


def _is_one_edit_apart(value, candidate):
    if value == candidate or abs(len(value) - len(candidate)) > 1:
        return False

    left = right = edits = 0
    while left < len(value) and right < len(candidate):
        if value[left] == candidate[right]:
            left += 1
            right += 1
            continue

        edits += 1
        if edits > 1:
            return False
        if len(value) == len(candidate):
            left += 1
            right += 1
        elif len(value) > len(candidate):
            left += 1
        else:
            right += 1

    if left < len(value) or right < len(candidate):
        edits += 1
    return edits == 1


def get_domain_warnings(hostname):
    """Return URL-host warnings that do not depend on the trained model."""
    registered_domain = get_registered_domain(hostname)
    registered_name = registered_domain.split(".", 1)[0]
    labels = hostname.split(".")
    words = {
        word
        for label in labels
        for word in re.split(r"[^a-z0-9]+", label.lower())
        if word
    }
    warnings = []

    if any(label.startswith("xn--") for label in labels):
        warnings.append(
            "The hostname contains an internationalized (punycode) label; verify it carefully."
        )

    for brand in sorted(KNOWN_BRANDS):
        if brand in words and registered_name != brand:
            warnings.append(
                f"The hostname mentions {brand} but is registered under {registered_domain}."
            )
            break

    if len(registered_name) >= 4 and any(
        len(brand) >= 4 and _is_one_edit_apart(registered_name, brand)
        for brand in KNOWN_BRANDS
    ):
        warnings.append(
            "The registered domain name resembles a known brand by one character."
        )

    return warnings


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

    try:
        parsed, hostname = parse_http_url(url)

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
