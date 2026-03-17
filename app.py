from flask import Flask
from flask_restful import Api
from services import user_service, expenses_service
from routes import auth_route

app = Flask(__name__)
app.secret_key = 'supersecretkey'
api = Api(app)

api.add_resource(user_service.UserRegister, '/users/register')
api.add_resource(user_service.UserLogin, '/users/login')
api.add_resource(expenses_service.ExpenseService, '/expenses')
app.register_blueprint(auth_route.auth_bp)