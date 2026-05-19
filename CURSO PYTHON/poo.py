"""PROGRAMACION ORIENTADA A OBJETOS
Convertir un elemento en un objeto (clase y objeto)
atributos y acciones"""

"""
Metodos son funciones o acciones dentro de una clase
"""

class Auto:
    def __init__(self, marca, color, cantidad_ruedas, velocidad_maxima):
        self.marca = marca
        self.color = color
        self.cantidad_ruedas = cantidad_ruedas
        self.velocidad_maxima = velocidad_maxima
        self.motores = [2.0, 3.0]
        self.marcas_establecidas = {"alta gama", "media gama", "baja gama"}

    def __repr__(self):
        return f"[marca:            { self.marca }, \n" \
               f"color:             { self.color }, \n" \
               f"cantidad_ruedas:   { self.cantidad_ruedas }, \n" \
               f"velocidad_maxima:  { self.velocidad_maxima }] \n \n"




    def acelerar(self):
        print(f"El auto ha acelerado hasta {self.velocidad_maxima}.")

    def frenar(self):
        print("El auto va a frenar")

aventador = Auto("Lamborgini", "blanco", 4, 320)
huracan = Auto("Lamborgini", "rojo", 4, 200)
print(aventador)
print(huracan)
print(huracan.marca)

aventador.acelerar()
aventador.frenar()
huracan.acelerar()
