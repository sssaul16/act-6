nombre_vendedor = input("Cual es tu nombre? ")
volu_ventas = float(input("Cual es el volumen de ventas que realizaste este mes? "))

if volu_ventas < 1000:
    print(f"{nombre_vendedor} andas bien out del jale mijo")
elif volu_ventas >= 1000 and volu_ventas <= 4999:
    print(f"{nombre_vendedor} andas en modo demo (prueba)")
elif volu_ventas >= 5000 and volu_ventas <= 9999:
    print(f"{nombre_vendedor} te conseguiste un bono del 5%")
elif volu_ventas >= 10000:
    print(f"{nombre_vendedor}te conseguiste un bono del 10%")
