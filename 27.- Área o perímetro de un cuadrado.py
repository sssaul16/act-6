import unicodedata

def limpiar(texto):
    texto = texto.lower()
    texto = ''.join(c for c in unicodedata.normalize('NFD', texto)
                    if unicodedata.category(c) != 'Mn')
    return texto

calculo = input("¿Qué quieres calcular del cuadrado? (Área o Perímetro): ")
calculo = limpiar(calculo)

if calculo == "area":
    print("Cálculo de 'Área'")
    lado = float(input("Dime el valor del lado del cuadrado: "))
    area = lado * lado
    print("El área del cuadrado es:", area)
elif calculo == "perimetro":
    print("Cálculo de 'Perímetro'")
    lado = float(input("Dime el valor del lado del cuadrado: "))
    perimetro = lado * 4
    print("El perímetro del cuadrado es:", perimetro)
else:
    print("Nene perrillo elegiste una opción que no hay")
