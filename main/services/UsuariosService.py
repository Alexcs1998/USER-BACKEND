from main.repositories import UsuariosRepository
from main.models import UsuarioModel

repository = UsuariosRepository()


class UsuariosService:

    def filtro(self, usuarios: UsuarioModel) -> list[UsuarioModel]:
        response = repository.filtro(usuarios)
        usuarios = self.crear_lista_usuarios_py(response)
        return usuarios

    def post(self, usuario: UsuarioModel) -> list[any]:
        validacion_post = self.validar_post_put(usuario)
        if(validacion_post[0] == 0):
            response = repository.post(usuario)
            if (response):
                nuevo_id = int(response[0])
                return [0, "Nuevo Usuario agregado correctamente.", nuevo_id]
            else:
                return [1, "Error al agregar el Usuario."]
        
    def find_by_id(self, id: int) -> UsuarioModel | None:
        response = repository.find_by_id(id)
        usuario = self.crear_usuario_py(response)
        return usuario
    
    def validar_post_put(self, usuario: UsuarioModel) -> list[any]:
        if(usuario.name is None):
            return [1, "El Nombre es obligatorio."]
        if(usuario.last_name is None):
            return [1, "El Apellido es obligatorio."]
        if(usuario.user_name is None):
            return [1, "El Nombre de Usuario es obligatorio."]
        if(usuario.email is None):
            return [1, "El Email es obligatorio."]
        if(usuario.password is None):
            return [1, "El Password es obligatorio."]
        return [0, "Pasó validación."]
    
    def delete(self, id: int) -> list[any]:
        usuario = self.find_by_id(id)
        if (usuario is None):
            return [1, "Usuario no encontrado."]
        response = repository.delete(id)
        if(response is None):
            return [1, f"No se pudo eliminar el usuario { usuario.name }"]
        return [0, f"Usuario { usuario.name} eliminado correctamente."]
    
    def put(self, usuario: UsuarioModel) -> list[any]:
        validacion = self.validar_post_put(usuario)
        if (validacion[0] == 0):
            response = repository.put(usuario)
            if(response):
                return [0, f"Usuario { usuario.name } actualizado correctamente."]
            return [1, f"Error al actualizar el Usuario { usuario.name }."]
        return validacion



    def crear_usuario_py(self, tupla: tuple) -> UsuarioModel | None:
        if(tupla):
            usuario = UsuarioModel(tupla[0], tupla[1], tupla[2], tupla[3], tupla[4], tupla[5])
            return usuario
        return None
    
    def crear_lista_usuarios_py(self, lista: list[tuple]) -> list[UsuarioModel]:
        usuarios = []
        for tupla in lista:
            usuario = self.crear_usuario_py(tupla)
            usuarios.append(usuario)
        return usuarios