tabla_a_calcular = int(input("Ingrese la tabla a calcular:"))
hasta_donde = int(input(f"Hasta que numero se calculara la tabla del {tabla_a_calcular}: "))

#Ciclo For
for i in range(hasta_donde):
    print(f"{tabla_a_calcular} x {i + 1} = {tabla_a_calcular * (i + 1)}")

#Ciclo while
while tabla_a_calcular > 10:
    print("Hola")
    tabla_a_calcular = tabla_a_calcular -1