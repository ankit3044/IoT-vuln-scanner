import re
from typing import Optional

def parse_version(text: str) -> Optional[str]:
    """Very basic semver-ish extraction from strings like 'fw v1.2.3 build 45'"""
    m = re.search(r'(\d+\.\d+(?:\.\d+)*)', text)
    return m.group(1) if m else None

def is_outdated(current: str, minimum: str) -> bool:
    def split(v): return [int(x) for x in v.split(".")]
    try:
        return split(current) < split(minimum)
    except Exception:
        return False
