from flask_restful import Resource
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import request, jsonify, make_response
from main.services import UsuariosService
from main.maps import UsuarioSchema

service = UsuariosService()
schema = UsuarioSchema()

class Usuarios(Resource):
    def post(self):
        usuario_json = request.get_json()
        usuario = schema.json_a_python(usuario_json)
        response = service.post(usuario)
        if(int(response[0]) == 0):
            return make_response(jsonify({
                "message": response[1],
                "code": 200,
                "data": response[2]
            }), 200)
        else:
            return make_response(jsonify({
                "message": response[1],
                "code": 200,
                "data": None
            }), 200)
        
    def put(self):
        usuario_json = request.get_json()
        usuario = schema.json_a_python(usuario_json)
        response = service.put(usuario)
        if(response[0] == 0):
            return make_response(jsonify({
                "message": response[1],
                "code":200,
                "data": True
            }), 200)
        else:
            return make_response(jsonify({
                "message": response[1],
                "code": 200,
                "data": None
            }), 200)

class UsuariosFiltro(Resource):

    def post(self):
        usuario_json = request.get_json()
        usuario = schema.json_a_python(usuario_json)
        response = service.filtro(usuario)
        if(len(response) > 0):
            usuarios = schema.dump(response, many=True)
            return make_response(jsonify({
                "message": f"Usuarios encontrados con valores ingresados.",
                "code": 200,
                "data": usuarios
            }), 200)
        else:
            return make_response(jsonify({
                "message": f"Sin datos de Usuarios con valores ingresados.",
                "code": 200,
                "data": None
            }), 200)

class UsuariosFiltroPaginador(Resource):

    def post(self):
        args = request.args
        pagina = int(args.get("pagina"))
        por_pagina = int(args.get("por_pagina"))
        usuario_json = request.get_json()
        usuario = schema.json_a_python(usuario_json)
        response = service.filtro(usuario)
        if(len(response) > 0):
            usuarios = schema.dump(response, many=True)
            paginas = [usuarios[i:i + por_pagina] for i in range(0, len(usuarios), por_pagina)]
            return make_response(jsonify({
                "message": "Usuarios encontrados con valores ingresados.",
                "code": 200,
                "data": paginas[pagina-1],
                "total": len(usuarios),
                "paginas": len(paginas)
            }), 200)
        else:
            return make_response(jsonify({
                "message": f"Sin datos de Usuarios encontrados con valores ingresados.",
                "code": 200,
                "data": None
            }), 200)
        
class Usuario(Resource):
    def get(self, id):
        response = service.find_by_id(id)
        if(response):
            usuario = schema.dump(response, many=False)
            return make_response(jsonify({
                "message": f"Usuario con id { id } encontrado.",
                "code": 200,
                "data": usuario
            }), 200)
        else:
            return make_response(jsonify({
                "message": f"Usuario con id { id } no encontrado.",
                "code": 200,
                "data": None
            }), 200)
        
    def delete(self, id: int):
        response = service.delete(id)
        if(int(response[0]) == 0):
            return make_response(jsonify({
                "message": response[1],
                "code": 200,
                "data": True
            }), 200)
        else:
            return make_response(jsonify({
                "message": response[1],
                "code": 200,
                "data": None
            }), 200)
    
