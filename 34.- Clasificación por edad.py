edad = int(input ("Cual es tu edad? "))

if (edad) < 0 or  (edad) > 120:
    print("Edad no valida")
elif (edad) < 10:
    print("Eres un niño")
elif (edad) >= 10 and (edad) <=17:
    print("Eres un adolecente")
elif (edad) >= 18 and (edad) <= 29:
    print("Eres un joven y tienes la edad necesaria para votar")
elif (edad) >= 30 and (edad) <= 59:
    print("Eres un adulto y tienes la edad necesaria para votar")
elif (edad) >= 60:
    print("Eres un adulto mayor y tienes la edad necesaria para votar")