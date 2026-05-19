def saludar():
    print("Hola que tal")


def saludar_persona(persona="Persona Generica"):
    print(f"Hola que tal {persona}")

saludar()
saludar_persona("Alejandro")


def sumar(num_1, num_2):
    return num_1 + num_2

def restar(num_1, num_2):
    return num_1 - num_2

def dividir(num_1, num_2):
    return num_1 / num_2

def multiplicar(num_1, num_2):
    return num_1 * num_2

resultado = sumar(5, 5)
print("este es el resultado", resultado)
print(sumar(2,7))


def calculadora():

    menu = int(input("""
    Elige una opcion...
    [1]Para Sumar
    [2]Para Restar
    [3]Para Dividir
    [4]Para multiplicar
    [5]Salir
    >>>"""))

    if(menu == 1):
        num_1 = int(input("Ingrese el primer numero a sumar: "))
        num_2 = int(input("Ingrese el segundo numero: "))
        resultado = sumar(num_1, num_2)
        print("RESULTADO:", resultado)
    elif(menu == 2):
        num_1 = int(input("Ingresa el primer numero a restar: "))
        num_2 = int(input("Ingresa el segundo numero a restar: "))
        resultado = restar(num_1, num_2)
        print("RESULTADO:", resultado)
    elif(menu == 3):
        num_1 = int(input("Inmgrese el primer numero a dividir: "))
        num_2 = int(input("Ingrese el segundo numero a dividir: "))
        resultado = dividir(num_1, num_2)
        print("RESULTADO:", resultado)
    elif(menu == 4):
        num_1 = int(input("Inmgrese el primer numero a multiplicar: "))
        num_2 = int(input("Ingrese el segundo numero a multiplicar: "))
        resultado = multiplicar(num_1, num_2)
        print("RESULTADO:", resultado)
    elif(menu == 5):
        print("Saliendo del programa...")
        exit()
    else:
        print("Esta opcion no esta diponible")
        exit()

while True:
    calculadora()

