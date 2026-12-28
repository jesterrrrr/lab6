from functools import wraps

from flask import Flask, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = "lab6-secret-key"

USERS = {
    "admin": generate_password_hash("admin123"),
    "student": generate_password_hash("student123"),
}


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


@app.route("/")
def index():
    if "user" in session:
        return redirect(url_for("profile"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        password_hash = USERS.get(username)
        if password_hash and check_password_hash(password_hash, password):
            session["user"] = username
            next_page = request.args.get("next") or url_for("profile")
            return redirect(next_page)
        error = "Неверное имя пользователя или пароль"
        return render_template("login.html", error=error), 401
    return render_template("login.html", error=error)


@app.route("/profile")
@login_required
def profile():
    return render_template("profile.html", username=session["user"])


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
