"""Restore the byte-identical original standalone dashboard from its transfer assets."""
from pathlib import Path
import base64
import gzip
import hashlib
import re

ROOT = Path(__file__).resolve().parent
ORIGINAL_SHA256 = "15c20318876604e89e8da2037e03e38e345c1e4a02df9698357c350fcc535d1b"

def dashboard_bytes():
    page = ROOT / "interactive_dashboard.html"
    if page.exists():
        current = page.read_bytes()
        if hashlib.sha256(current).hexdigest() == ORIGINAL_SHA256:
            return current
    parts = []
    for index in range(1, 4):
        text = (ROOT / "assets" / f"dashboard_part_{index}.js").read_text(encoding="ascii")
        match = re.fullmatch(r'window\.loanDashboardParts\.push\("([A-Za-z0-9+/=]+)"\);\s*', text)
        if not match:
            raise ValueError(f"Invalid dashboard asset {index}")
        parts.append(match.group(1))
    original = gzip.decompress(base64.b64decode("".join(parts), validate=True))
    if hashlib.sha256(original).hexdigest() != ORIGINAL_SHA256:
        raise ValueError("Dashboard checksum mismatch")
    return original

if __name__ == "__main__":
    page = ROOT / "interactive_dashboard.html"
    page.write_bytes(dashboard_bytes())
    print(f"Restored and verified: {page}")
