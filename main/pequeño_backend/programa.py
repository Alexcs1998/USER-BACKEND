import funciones
while True:

    menu = int(input("""
Elija la opción que mas le convenga:
[1]Para agregar una nueva pelicula: 
[2]Para obtener peliculas:
[3]Para buscar por id
[4]Para eliminar pelicula: 
[5]Para salir del programa: 
>>> """))
    
    if (menu == 1):
        funciones.agregar_pelicula()
    elif (menu == 2):
        funciones.obtener_peliculas()
    elif (menu == 3):
        funciones.eliminar_pelicula(id)
    elif (menu == 4):
        print("Saliendo del programa...")
        exit()