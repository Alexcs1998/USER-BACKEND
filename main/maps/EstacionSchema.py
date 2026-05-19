from marshmallow import Schema, fields, post_load, post_dump
from main.models import EstacionModel

class EstacionSchema(Schema):
    id = fields.Integer(required=False)
    clave_iata = fields.String(required=False)
    clave_oaci = fields.String(required=False)
    denominacion = fields.String(required=False)
    zona_especifica = fields.Integer(required=False)
    adcripcion_dos = fields.String(required=False)
    adcripcion_uno = fields.String(required=False)
    tipo = fields.String(required=False)

    @post_load
    def json_a_python(self, data, **kwargs) -> EstacionModel:
        return EstacionModel(**data)
    
    @post_dump
    def python_a_json(self, data: EstacionModel, **kwargs):
        return {
            key : value for key, value in data.items()
        }
    
