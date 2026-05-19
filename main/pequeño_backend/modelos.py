class Pelicula:
    def __init__(self, id, name, duracion, id_genero):
        self.id = id
        self.name = name
        self.duracion = duracion
        self.id_genero = id_genero

    def __repr__(self):
        return f"[id:       { self.id }, \n" \
               f"name:      { self.name }. \n" \
               f"duracion:  { self.duracion }. \n" \
               f"id_genero: { self.id_genero }] \n \n"

    
class Genero:
    def __init__(self, name):
        self.name = name

class Catalogo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.peliculas = []