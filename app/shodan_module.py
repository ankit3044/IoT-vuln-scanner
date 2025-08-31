from typing import Optional, Dict, Any
import os

def check_shodan_exposure(ip: str) -> Optional[Dict[str, Any]]:
    """Returns minimal Shodan exposure info if SHODAN_API_KEY is set; else None."""
    api_key = os.getenv("SHODAN_API_KEY")
    if not api_key:
        return None
    try:
        import shodan
        api = shodan.Shodan(api_key)
        res = api.host(ip)
        return {
            "ip": res.get("ip_str"),
            "ports": res.get("ports", []),
            "vulns": res.get("vulns", []),
            "data_count": len(res.get("data", []))
        }
    except Exception:
        return None
