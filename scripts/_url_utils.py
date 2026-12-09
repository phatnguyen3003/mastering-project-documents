"""Shared URL utilities for sample manifest scripts."""

from __future__ import annotations

import urllib.parse


def normalize_url(url: str) -> str:
    """Convert GitHub blob URLs to raw.githubusercontent.com URLs."""
    parsed = urllib.parse.urlparse(url)
    if parsed.netloc.lower() == "github.com":
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) >= 5 and parts[2] == "blob":
            owner, repo, _, ref = parts[:4]
            rest = "/".join(parts[4:])
            return f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{rest}"
    return url
