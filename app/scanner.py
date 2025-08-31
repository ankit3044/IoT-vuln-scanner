import socket
from contextlib import closing
from typing import List, Dict, Any, Tuple

COMMON_PORTS = [22, 23, 80, 443, 554, 8080, 8883, 1883, 5353, 49152]

def scan_port(host: str, port: int, timeout: float = 0.6) -> Tuple[bool, str]:
    """Return (is_open, banner)"""
    try:
        with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                # try a very small banner grab
                banner = ""
                try:
                    s.sendall(b"\\n")
                    data = s.recv(64)
                    banner = data.decode(errors="ignore").strip()
                except Exception:
                    pass
                return True, banner
    except Exception:
        pass
    return False, ""

def quick_scan(host: str) -> List[Dict[str, Any]]:
    results = []
    for p in COMMON_PORTS:
        is_open, banner = scan_port(host, p)
        if is_open:
            results.append({"port": p, "status": "open", "banner": banner})
    return results
