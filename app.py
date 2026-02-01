from flask import Flask, render_template, request

app = Flask(__name__)

FLAG = "cyber{robots_reveal_paths}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/secret", methods=["GET", "POST"])
def secret():
    message = ""
    if request.method == "POST":
        if request.form.get("flag") == FLAG:
            return render_template("success.html")
        else:
            message = "❌ Wrong flag."

    return render_template("secret.html", message=message)

@app.route("/robots.txt")
def robots():
    return """User-agent: *
Disallow: /secret
"""
