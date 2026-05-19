from flask import Flask
from dotenv import load_dotenv
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_restful import Api

api = Api()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    CORS(app)

    load_dotenv()

    import main.controllers as controllers

    #!- Usuarios
    api.add_resource(controllers.Usuarios, "/usuarios")
    api.add_resource(controllers.UsuariosFiltro, "/usuarios/filtro")
    api.add_resource(controllers.UsuariosFiltroPaginador, "/usuarios/filtro-paginador")
    api.add_resource(controllers.Usuario, "/usuarios/<id>")

    #!- Estaciones
    api.add_resource(controllers.Estaciones, "/estaciones")
    api.add_resource(controllers.EstacionesFiltro, "/estaciones/filtro")
    api.add_resource(controllers.EstacionesFiltroPaginador, "/estaciones/filtro-paginador")
    api.add_resource(controllers.Estacion, "/estaciones/<id>")
    
   #!- Productos
   

    api.init_app(app)
    app.config["JWT_SECRET_KEY"] = "$3cret"
    #app.config["JWT_ACCESS_TOKEN_EXPIRES"]=3600
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = 32400
    jwt.init_app(app)

    return app