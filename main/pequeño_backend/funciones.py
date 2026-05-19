from modelos import Pelicula, Genero, Catalogo
import sql

def agregar_pelicula():
    nombre = str(input("Ingrese el nombre de la pelicula: "))
    duracion = int(input("Ingrese la duración en minutos: "))
    id_genero = int(input("Ingrese el género de la pelicula: "))

    pelicula = Pelicula(nombre, duracion, id_genero)
    sql.agregar_pelicula(pelicula)

catalogo = Catalogo("Peliculas")
def obtener_peliculas():
    peliculas = sql.obtener_peliculas()
    for pelicula in peliculas:
        guardar_pelicula = Pelicula(pelicula[0], pelicula[1], pelicula[2])
        catalogo.peliculas.append(guardar_pelicula)

    for pelicula in catalogo.peliculas:
        print(f"""\
Nombre de la pelicula: {pelicula.name}
Duracion de la pelicula {pelicula.duracion} min
Genero de la pelicula: {pelicula.id_genero}
""")
        
def eliminar_pelicula(id):
    id = int(input("Ingrese el id de la pelicula a eliminar: "))
    pelicula = sql.obtener_pelicula(id)
    if (pelicula is None):
        return [1, "No se pudo obtener la pelicula"]
    response = sql.eliminar_pelicula(id)
    if(response is None):
        return [1, "No se pudo eliminar la pelicula"]
    return [0, f"Pelicula eliminada correctamente."]


def obtener_pelicula(id):
    id = str(input("Ingresa el id de la pelicula: "))
    peliculas = sql.obtener_pelicula(id)
    print("SQL:", peliculas)
    pelicula = crear_pelicula_py(peliculas)
    print("PELICULA:", pelicula)
    return pelicula

def crear_pelicula_py( tupla: tuple) -> Pelicula | None:
    if(tupla):
        pelicula = Pelicula(tupla[0],tupla[1],tupla[2],tupla[3])
        return pelicula
    return None