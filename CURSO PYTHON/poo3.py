#Objetos dentro de objetos

class Catalogo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.peliculas = []

class Peliula:
    def __init__(self, nombre, duracion, genero):
        self.nombre = nombre
        self.duracion = duracion
        self.genero = genero

    def __repr__(self):
        return f"[nombre:    { self.nombre }, \n" \
               f"duracion:   { self.duracion }, \n" \
               f"genero:     { self.genero }] \n \n"
    
catalogo_1 = Catalogo("Catalogo de Terror")
pelicula = Peliula("Actividad Paranormal", 120, "Terror")
print(catalogo_1.peliculas)
catalogo_1.peliculas.append(pelicula)
print(catalogo_1.peliculas[0].genero)

