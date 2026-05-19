class Pelicula:
    def __init__(self, name, duracion, id_genero):
        self.name = name
        self.duracion = duracion
        self.id_genero = id_genero

    
class Genero:
    def __init__(self, name):
        self.name = name

class Catalogo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.peliculas = []
