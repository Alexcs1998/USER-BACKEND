class Persona:

    def __init__(self, name:str, age:int, mail:str) -> None:
        self.__name = name
        self.__age = age
        self.__mail = mail

    @property
    def name(self) -> str:
        return self.__name
    
    @name.setter
    def name(self, name:str) -> None:
        self.__name = None

    @name.deleter
    def name(self) -> None:
        del self.__name

def main() -> None:
    persona = Persona(name="Alejandro", age=28, mail="@gmail.com")
    print(persona.name)
    persona.name = "Alex"
    print(persona.name)
