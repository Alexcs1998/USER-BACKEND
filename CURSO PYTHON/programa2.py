import programa1

print(programa1.saludar("Alejandro"))
user = programa1.Usuario("Alejandro", "@gmail.com")
print(user.nombre)

from programa1 import Usuario

user = Usuario("Alejandro", "@gmail.com")
print(user.email)

