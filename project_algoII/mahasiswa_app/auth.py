from flask import Blueprint, render_template, request, redirect, session

auth_bp = Blueprint("auth", __name__)

USERS = {"admin": "admin123"}

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]
        if u in USERS and USERS[u] == p:
            session["username"] = u
            return redirect("/dashboard")
        error = "Username/password salah"
    return render_template("login.html", error=error)

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
