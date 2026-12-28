import os

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template(
        "heroku.html",
        service="lab6",
        python_version=os.environ.get("PYTHON_VERSION", "3.11"),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
