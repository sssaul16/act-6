dividiendo = int(input("Dime el dividendo:"))
divisor = int(input("Dime el divisor:"))

if divisor >=1:
    resultado = dividiendo / divisor
    print("El resultado es: ", resultado)
elif divisor == 0:
        print("No se puede dividir entre 0 perillo porque da syntaxis error")