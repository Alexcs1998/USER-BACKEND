from flask_restful import Resource
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import request, jsonify, make_response
from main.services import EstacionesService
from main.maps import EstacionSchema

service = EstacionesService()
schema = EstacionSchema()

class Estaciones(Resource):
    def post(self):
        estacion_json = request.get_json()
        estacion = schema.json_a_python(estacion_json)
        response = service.post(estacion)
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
        estacion_json = request.get_json()
        estacion = schema.json_a_python(estacion_json)
        response = service.put(estacion)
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

class EstacionesFiltro(Resource):
    def post(self):
        estacion_json = request.get_json()
        estacion = schema.json_a_python(estacion_json)
        response = service.filtro(estacion)
        if(len(response) > 0):
            estaciones = schema.dump(response, many=True)
            return make_response(jsonify({
                "message": f"Estaciones encontradas con valores ingresados.",
                "code": 200,
                "data": estaciones
            }), 200)
        else:
            return make_response(jsonify({
                "message": f"Sin datos de Estaciones con valores ingresados.",
                "code": 200,
                "data": None
            }), 200)
        
class EstacionesFiltroPaginador(Resource):
    def post(self):
        args = request.args
        pagina = int(args.get("pagina"))
        por_pagina = int(args.get("por_pagina"))
        estacion_json = request.get_json()
        estacion = schema.json_a_python(estacion_json)
        response = service.filtro(estacion)
        if(len(response) > 0):
            estaciones = schema.dump(response, many=True)
            paginas = [estaciones[i:i + por_pagina] for i in range(0, len(estaciones), por_pagina)]
            return make_response(jsonify({
                "message": "Estaciones encontradas con valores ingresados.",
                "code": 200,
                "data": paginas[pagina-1],
                "total": len(estaciones),
                "paginas": len(paginas)
            }), 200)
        else:
            return make_response(jsonify({
                "message": f"Sin datos de Estaciones encontrados con valores ingresados.",
                "code": 200,
                "data": None
            }), 200)
        
class Estacion(Resource):
    def get(self, id):
        response = service.find_by_id(id)
        if(response):
            estacion = schema.dump(response, many=False)
            return make_response(jsonify({
                "message": f"Estacion con id { id } encontrada.",
                "code": 200,
                "data": estacion
            }), 200)
        else:
            return make_response(jsonify({
                "message": f"Estación con id { id } no encontrado.",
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