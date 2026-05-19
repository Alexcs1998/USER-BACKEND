#CLASES PADRES E HIJAS
#Clase principal
class Animal:
    def __init__(self, edad, numero_patas, alimentacion):
        self.edad = edad
        self.numero_patas = numero_patas
        self.alimentacion = alimentacion

    def __repr__(self):
        return f"[edad:         { self.edad }, \n" \
               f"numero_patas:  { self.numero_patas }, \n" \
               f"alimentacion:  { self.alimentacion }] \n \n"
    
    def caminar(self):
        print("El animal camina")

    def correr(self):
        print("El animal corre")

#Hereda de la clase ANIMAL
class Perro(Animal):
    raza = None
    ladrido = None
    pelaje = None

    def ladrar(self):
        print("El perror ladra")

    def morder(self):
        print("El perro muerde")

perro = Perro(5, 4, "carnivoro")
perro.raza = "Caniche"
perro.ladrido = "Fuerte"
perro.pelaje = "Blanco"

print(perro)
print(perro.raza)
print(perro.ladrido)
print(perro.pelaje)

class Gato(Animal):
    def saltar(self):
        print("El gato saltó")

perro.correr()
perro.caminar()
perro.ladrar()