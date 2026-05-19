#Diccionario {}

palabras_ingles = {"Hello": "Hola", "day": "dia", "veinte": 20}
print(palabras_ingles)
print(palabras_ingles["Hello"])

palabras_ingles["hello"] = "salout"
print(palabras_ingles)
print(palabras_ingles["hello"])

palabras_ingles["night"] = "noche"
print(palabras_ingles)

del(palabras_ingles["night"])
print(palabras_ingles)

print(palabras_ingles["veinte"] + 2)

for palbra in palabras_ingles:
    print(palbra)

for traduccion in palabras_ingles:
    print(f"{traduccion}: {palabras_ingles[traduccion]}")

for key, valor in palabras_ingles.items():
    print(key, valor)

#JSON o Diccionario/P ython
producto = {
    "nombre": "Refrigerador",
    "precio": "200",
    "stock": 20,
    "id": 2
}