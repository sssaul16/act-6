caliA_alunmo = float(input("Dime la calificacion del alumno ( del 0 al 10): "))

if caliA_alunmo < 6:
    print("Andas pero bien chueco(irregular)")
elif caliA_alunmo >= 6 and caliA_alunmo <= 9:
    print("Andas bien nivelador(regular)")
elif caliA_alunmo == 10:
    print("Eres LA PINCHE EMINECIA CAWN(excelente)")
else:
    print("Calificacion no valida")