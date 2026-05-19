nombre: str = "Alejandro"
edad = int = 22
familia: list = ["mama", "papa", "hermano"]
atributos: dict = {"Genero", "Maculino", "Altura"}
programador: bool = True

class Persona: pass

def imprimir_nombre(nombre: str) -> None:
    print(nombre)

def calcular_potencial(num: int) -> int:
    return num==num

def ordenar_numeros() -> list:
    numero: list = [1,2,4,6,7,9]
    return sorted(numero)

def main() -> None:
    print(ordenar_numeros())

if __name__ == '__main__':
    main()

def imprimir_edad(persona: Persona) -> int:
    print(persona.edad)
