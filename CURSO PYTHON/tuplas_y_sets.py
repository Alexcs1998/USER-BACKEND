"""
Tuplas inmutables ()
"""

tupla = ("Alejandro", 28, ["Cuevas", "Sanchez"])
print(tupla)
print(tupla[0])
print(tupla[-1])

print(len(tupla))

"""
Para modificar una tupla la debes convertir en una lista
agregas el elemento y lo regresas a otra tupla
"""
tupla = list(tupla)
tupla.append(200)
tupla = tuple(tupla)
print(tupla)

#SET
nuestro_set = {21,21,21,22,23,24}
print(nuestro_set)