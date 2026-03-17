from flask import Blueprint, render_template, request, redirect, url_for, session
from services.expenses_service import ExpenseService
from services.user_service import UserLogin, UserRegister

auth_bp = Blueprint('auth_bp', __name__)
userService = UserLogin()
userRegister = UserRegister()
expenseService = ExpenseService()

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        result = userService.post()
        if result[1] == 200: 
            return {'message': 'Login successful! Redirecting to dashboard...', 'redirect': '/dashboard'}, 200
        return result

    return render_template("login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        result = userRegister.post()
        if result[1] == 201:
            return {'message': 'Registration successful! Redirecting to login...', 'redirect': '/login'}, 200
        return result

    return render_template("register.html")

@auth_bp.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if request.method == "POST":
        expenseService.post()
    else:
        expenseService.get()
    return render_template("expenses_dashboard.html")