from marshmallow import Schema, fields, post_load, post_dump
from main.models import UsuarioModel

class UsuarioSchema(Schema):
    id = fields.Integer(required=False)
    name = fields.String(required=False)
    last_name = fields.String(required=False)
    email = fields.String(required=False)
    user_name = fields.String(required=False)
    password = fields.String(required=False)

    @post_load
    def json_a_python(self, data, **kwargs) -> UsuarioModel:
        return UsuarioModel(**data)
    
    @post_dump
    def python_a_json(self, data: UsuarioModel, **kwargs):
        return {
            key : value for key, value in data.items()
        }