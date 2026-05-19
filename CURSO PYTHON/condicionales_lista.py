lista = [1,2,3,4,5]

if 6 not in lista:
    print("No existe ese numero")

try:
    menu = int(input("Ingresa un opcion valida:"))
    print(f"Ha ingresado la opcion {menu}")
except ValueError as error:
    print(f"No puede ingresar ese tipo de dato, error: {error}")

    