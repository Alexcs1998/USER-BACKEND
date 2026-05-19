from main.repositories import EstacionesRepository
from main.models import EstacionModel

repository = EstacionesRepository()

class EstacionesService:

    def filtro(self, estaciones: EstacionModel) -> list[EstacionModel]:
        response = repository.filtro(estaciones)
        estaciones = self.crear_lista_estaciones_py(response)
        return estaciones


    def post(self, estacion: EstacionModel) -> list[any]:
        validacion_post = self.validar_post_put(estacion)
        if(validacion_post[0] == 0):
            response  = repository.post(estacion)
            if(response):
                nuevo_id = int(response[0])
                return [0, "Nueva Estación agregada correctamente", nuevo_id]
            else:
                return [1, "Error al agregar la Estación."]
            
    def put(self, estacion: EstacionModel) -> list[any]:
        validacion_put = self.validar_post_put(estacion)
        if(validacion_put[0] == 0):
            response = repository.put(estacion)
            if(response):
                return [0, f"Estacion { estacion.denominacion } actualizada correctamente."]
            return [1, f"Error al actualizar la Estación { estacion.denominacion }."]
        return validacion_put

    def validar_post_put(self, estacion: EstacionModel) -> list[any]:
        if(estacion.clave_iata is None):
            return [1, "La Clave IATA es obligatoria."]
        if(estacion.denominacion is None):
            return [1, "La Denominación es obligatoria."]
        if(estacion.tipo is None):
            return [1, "El Tipo es obligatorio."]
        return [0, "Pasó validación."]
    
    def delete(self, id: int) -> bool | None:
        estacion = self.find_by_id(id)
        if (estacion is None):
            return [1, "Estacion no encontrada"]
        response = repository.delete(id)
        if(response is None):
            return [1, f"No se pudo eliminar la Estacion { estacion.denominacion }"]
        return [0, f"Estación {estacion.denominacion} eliminada corretamente"]
    
    def find_by_id(self, id: int) -> tuple | None:
        response = repository.find_by_id(id)
        estacion = self.crear_estacion_py(response)
        return estacion

    def crear_estacion_py(self, tupla: tuple) -> EstacionModel | None:
        if(tupla):
            estacion = EstacionModel(tupla[0],tupla[1],tupla[2],tupla[3],tupla[4],tupla[5],tupla[6],tupla[7])
            return estacion
        return None
    
    def crear_lista_estaciones_py(self, lista: list[tuple]) -> list[EstacionModel]:
        estaciones = []
        for tupla in lista:
            estacion = self.crear_estacion_py(tupla)
            estaciones.append(estacion)
        return estaciones