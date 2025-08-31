from flask import Flask, render_template, request, redirect, url_for
from app.scanner import quick_scan
from app.shodan_module import check_shodan_exposure

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        target = request.form.get("target")
        do_shodan = request.form.get("shodan") == "on"
        ports = quick_scan(target)
        shodan = check_shodan_exposure(target) if do_shodan else None
        return render_template("results.html", target=target, ports=ports, shodan=shodan)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
