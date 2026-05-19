#METODOS
class Usuario:
    cantidad_usuario = 100
    def __init__(self, nombre, apellido, edad, persona_masculina):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.persona_masculina = persona_masculina
        self.premium = False

    def __repr__(self):
        return f"[nombre:            { self.nombre }, \n" \
               f"apellido:           { self.apellido }, \n" \
               f"edad:               { self.edad }, \n" \
               f"persona_masculina:  { self.persona_masculina }, \n" \
               f"premium:            { self.premium }] \n \n"
    

    def convertir_premium(self):
        self.premium = True

    def mirar_peliculas(self):
        if self.premium:
            print("El usuario puede ver las peliculas.")
        else:
            print("No eres premium")

    @staticmethod
    def usuario_mayor(edad):
        return edad >= 18
    
    @classmethod
    def cantidad_usuarios(cls):
        return cls.cantidad_usuario
            

usuario = Usuario.cantidad_usuarios()
print(usuario)

# usuario = Usuario("Alejandro", "Cuevas", 28, True)
# print(usuario)
# print(usuario.premium)
# usuario.mirar_peliculas()
# usuario.convertir_premium()
# print(usuario)
# print(usuario.premium)
# usuario.mirar_peliculas()

mayor = Usuario.usuario_mayor(18)
print(mayor)