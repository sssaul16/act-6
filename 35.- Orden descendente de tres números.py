dato_1 = int(input("Dame el primer numero: "))
dato_2 = int(input("Dame el segundo numero: "))
dato_3 = int(input("Dame el tercer numero: ")) 

if dato_1 >= dato_2 and dato_1 >= dato_3:
    if dato_2 >= dato_3:
        print("El orden de mayor a menor es: ", dato_1, dato_2, dato_3)
    else:
        print("El orden de mayor a menor es: ", dato_1, dato_3, dato_2)
elif dato_2 >= dato_1 and dato_2 >= dato_3:
    if dato_1 >= dato_3:
        print("El orden de mayor a menor es: ", dato_2, dato_1, dato_3)     
    else:
        print("El orden de mayor a menor es: ", dato_2, dato_3, dato_1)     
elif dato_3 >= dato_1 and dato_3 >= dato_2:
    if dato_1 >= dato_2:
        print("El orden de mayor a menor es: ", dato_3, dato_1, dato_2)     
    else:
        print("El orden de mayor a menor es: ", dato_3, dato_2, dato_1)