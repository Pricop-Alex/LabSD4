from flask import Flask
from flask_restful import Api
from services import user_service
from routes import auth_route   

app = Flask(__name__)
api = Api(app)

api.add_resource(user_service.UserRegister, '/users/register')
api.add_resource(user_service.UserLogin, '/users/login')
app.register_blueprint(auth_route.auth_bp)