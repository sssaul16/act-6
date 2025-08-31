num_1 = int(input("Ingres al primer numero: "))
num_2 = int(input("Ingres al segundo numero: "))

if num_1 > num_2:
    print(f"El numero mayor es: {num_1}")
elif num_2 > num_1:
    print(f"El numero mayor es: {num_2}")
else:
    print("Los numeros son iguales")