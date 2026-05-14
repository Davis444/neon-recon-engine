from urllib.parse import urlparse


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url.startswith("http"):
        url = "https://" + url
    return url


def get_domain(url: str) -> str:
    return urlparse(url).netloc