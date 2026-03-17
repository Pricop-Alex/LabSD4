from flask import Blueprint, render_template, request, session, redirect, url_for
from services.user_service import UserLogin, UserRegister

auth_bp = Blueprint('auth_bp', __name__)
userService = UserLogin()
userRegister = UserRegister()

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        result = userService.post()
        if result[1] == 200:  # Success
            data = request.get_json()
            session['username'] = data['username']
            return redirect(url_for('auth_bp.dashboard'))
        return result

    return render_template("login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        result = userRegister.post()
        if result[1] == 201:  # Success
            data = request.get_json()
            session['username'] = data['username']
            return redirect(url_for('auth_bp.dashboard'))
        return result

    return render_template("register.html")

@auth_bp.route("/dashboard")
def dashboard():
    if 'username' not in session:
        return redirect(url_for('auth_bp.login'))
    return render_template("dashboard.html", username=session['username'])

@auth_bp.route("/logout")
def logout():
    session.pop('username', None)
    return redirect(url_for('auth_bp.login'))