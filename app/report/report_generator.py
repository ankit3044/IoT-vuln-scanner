from datetime import datetime
from jinja2 import Template

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>IoT Scan Report - {{ target }}</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 24px; }
    h1,h2 { margin-bottom: 0.4rem; }
    .meta { color: #444; }
    table { border-collapse: collapse; width: 100%; margin-top: 12px; }
    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
    th { background: #f6f6f6; }
    .badge { display:inline-block; padding:4px 8px; border-radius: 8px; background:#eee; }
  </style>
</head>
<body>
  <h1>IoT Vulnerability Scan Report</h1>
  <p class="meta">Target: <strong>{{ target }}</strong> &middot; Generated: {{ ts }}</p>

  <h2>Open Ports</h2>
  {% if ports %}
    <table>
      <tr><th>Port</th><th>Status</th><th>Banner</th></tr>
      {% for row in ports %}
      <tr><td>{{ row.port }}</td><td>{{ row.status }}</td><td>{{ row.banner }}</td></tr>
      {% endfor %}
    </table>
  {% else %}
    <p><span class="badge">No common ports open</span></p>
  {% endif %}

  {% if http_auth is not none %}
  <h2>Default Credential Check (HTTP Basic)</h2>
  <p>Path: {{ http_auth.path }} | Attempted {{ http_auth.attempts }} combos | Success: {{ http_auth.success }}</p>
  {% endif %}

  {% if shodan %}
  <h2>Shodan Exposure</h2>
  <p>Indexed IP: {{ shodan.ip }} | Known open ports: {{ shodan.ports }} | Known vulns: {{ shodan.vulns }}</p>
  {% endif %}
</body>
</html>
"""

def build_html_report(target: str, ports, http_auth=None, shodan=None) -> str:
    tpl = Template(HTML_TEMPLATE)
    return tpl.render(
        target=target,
        ts=datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        ports=ports,
        http_auth=http_auth,
        shodan=shodan
    )
