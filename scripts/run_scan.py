import argparse, os
from pathlib import Path
from app.scanner import quick_scan
from app.report.report_generator import build_html_report
from app.shodan_module import check_shodan_exposure

def main():
    parser = argparse.ArgumentParser(description="IoT Vulnerability Scanner (educational)")
    parser.add_argument("--target", required=True, help="Target IP/host")
    parser.add_argument("--out", default="reports", help="Output directory for HTML report")
    parser.add_argument("--http-path", default="/", help="HTTP path for basic-auth checks (not implemented in CLI demo)")
    parser.add_argument("--check-default-creds", action="store_true", help="(Placeholder) Toggle default-cred checks")
    args = parser.parse_args()

    ports = quick_scan(args.target)
    shodan = check_shodan_exposure(args.target)

    html = build_html_report(args.target, ports, http_auth=None, shodan=shodan)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"scan-{args.target.replace(':','-').replace('/','_')}.html"
    out_file.write_text(html, encoding="utf-8")
    print(f"[+] Report written to: {out_file}")

if __name__ == "__main__":
    main()
