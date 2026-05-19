edad = int(input("Ingresa tu edad:"))
masculino = False
sexo = int(input("""
Ingrese su sexo
[1] Para Masculino
[2] Para Femenino
>>>"""))
if(sexo == 1):
    masculino = True
elif(sexo == 2):
    masculino = False
else:
    print("Esta opcion no es valida")
    exit()

if(edad >= 18 and edad <= 65):
    if(masculino):
        print(f"Hola caballero de {edad} años de edad.")
    else:
        print(f"Hola dama de {edad} años de edad.")
else:
    print("Lo siento, debes ser mayor de edad.")
    exit()