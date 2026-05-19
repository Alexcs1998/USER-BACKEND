nombre = "Rigoberto"
edad = 15
persona_masculina = True
persona_femenina = False

if (nombre == "Alejandro"):
    print("Estas en lo correcto")
elif(nombre == "Roberto"):
    print("Estas en lo correcto x2")
else:
    print("Decidete como te quieres llamar")
    if(nombre == "Rigoberto"):
        print(f"OK ok ya sabemos que te llamas {nombre}")

#Operadores matematicos >= o <=
# >= Mayor o igual
# <= Menor o igual
if edad >= 18:
    print("De acuerdo, eres mayor de edad")
else:
    print("No pasas por se menor")

#and (y)
if(persona_masculina == True and persona_femenina == False):
    print("Se cumplieron una de las dos")
else:
    print("Entonces que eres")

if(persona_masculina is not True):
    print("Eres Femenino")
else:
    print("Eres Masculino")