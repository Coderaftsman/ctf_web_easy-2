from flask import Flask, render_template, request
import os

app = Flask(__name__)

FLAG = "cyber{robots_reveal_paths}"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/secret", methods=["GET", "POST"])
def secret():
    message = ""

    if request.method == "POST":
        submitted_flag = request.form.get("flag", "").strip()

        if submitted_flag == FLAG:
            return render_template("success.html")
        else:
            message = "❌ Wrong flag."

    return render_template("secret.html", message=message)


@app.route("/robots.txt")
def robots():
    return """User-agent: *
Disallow: /secret
"""


# ✅ Works for BOTH localhost and Nimbus
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
