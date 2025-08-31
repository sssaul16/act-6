precio_uni = float(input("Dime el precio unitario del producto: "))
cant_vendida = int(input("Dime la cantidad vendida: "))
total_egresos = int(input("Dime el total de egresos: "))

ingre_total = precio_uni * cant_vendida

if ingre_total < total_egresos:
    print("No sabes administrar una empresaaaa pendejo")
elif ingre_total == total_egresos:
    print("Si le sabes pero te falta todavia pa generar mas")
elif ingre_total > total_egresos:
    print("Eres un empresario exitoso, sigue asi")
    