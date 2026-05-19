#Listas / Variable con lista de elementos []
nombres = ["Alejandro", "Eduado", "Ricardo", "Raul"]
edades = [24, 34, 15, 14]
#Lista de listas
apellidos = [
    ["Cuevas", "Sanchez"], 
    ["Sanchez", "Sanchez"],
    ["Alejandro", 28, True]
    ]


print(nombres)
#Agregar un elementoa a la lista
nombres.append("Ramon") 
print(nombres)
#Eliminar elemento
nombres.pop()
print(nombres)
#Saber cantidad de elementos
elementos = len(nombres)
print(elementos)
#Acceder al elemento por el indice
print(nombres[0:2])
#Acceder al elemento de la lista y al elemento de esa lista
print(apellidos[1][0])
print(apellidos)
#Elemento mas grande y chico lista
print(max(edades))
print(min(edades))
print(sorted(edades))
#Eliminar elementos existente
edades.remove(15)
print(edades)

#Recorrer una lista
for nombre in nombres:
    print(nombre)

#Lista por comprension
pares = []
for i in range(100):
    if i % 2 == 0:
        pares.append(i)
print(pares)

pares = [i for i in range(50) if i % 2 == 0]
print(pares)
