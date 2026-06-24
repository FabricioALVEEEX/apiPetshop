from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_marshmallow import Marshmallow
from flask_restful import Api
from dotenv import load_dotenv
from flasgger import Swagger
from flask_jwt_extended import JWTManager
import os

# Importe o módulo de conexão diretamente para evitar erros de import string
import connection 

load_dotenv()

app = Flask(__name__)

# CORREÇÃO: Passar o módulo importado, não uma string
app.config.from_object(connection)

# Configurações Adicionais
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'minha_chave_super_secreta_2026_123456')

# Inicialização das extensões
db = SQLAlchemy(app)
migrate = Migrate(app, db)
ma = Marshmallow(app)
api = Api(app)
jwt = JWTManager(app)

# Callbacks do JWT
@jwt.unauthorized_loader
def custom_missing_jwt_callback(error):
    return jsonify({'message': str(error)}), 401

@jwt.invalid_token_loader
def custom_invalid_token_callback(error):
    return jsonify({'message': str(error)}), 422

@jwt.expired_token_loader
def custom_expired_token_callback(jwt_header, jwt_payload):
    return jsonify({'message': 'Token expirado.'}), 401

# Configuração do Swagger
swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API SGU",
        "description": "API Flask com JWT",
        "version": "1.0"
    },
    "securityDefinitions": {
        "Bearer": {
            "type": "apiKey",
            "name": "Authorization",
            "in": "header",
            "description": "Digite: Bearer {seu_token}"
        }
    },
    "security": [{"Bearer": []}]
}

swagger = Swagger(app, template=swagger_template)

# IMPORTAÇÃO DOS MODELOS E VIEWS
# Importante: Estas importações devem ocorrer após a inicialização do 'db'
from .models.usuario_model import UsuarioModel
from .models.pet_model import PetModel
from .models.agendamento_model import AgendamentoModel

from src.views import usuario_view, pet_view, agendamento_view