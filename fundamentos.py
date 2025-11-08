# variables
name = "ruperto" # string
last_name = "perez" # string
age = 25 # int
height = 1.75 # float
is_student = True # boolean

# operadores de comparacion
# mayor que >
# menor que <
# igual a ==
# diferente a !=
# mayor o igual que >=
# menor o igual que <=

# condicionales
# if age >= 18:
#     print("eres mayor de edad")
# else:
#     print("eres menor de edad")

# condicionales encadenados
# week_day = "sabado"

# if week_day == "lunes":
#     print("Es lunes")

# elif week_day == "martes":
#     print("Es martes")

# elif week_day == "miercoles":
#     print("Es miercoles")

# else:
#     print("No es lunes, martes ni miercoles")

# operadores logicos
# and
# or
# not

# evaluar entrada a discoteca
# fines de semana (viernes y sabado) despues de las 21:00
week_day = input("ingresa el dia:")
age = int(age)

if (week_day == "sabado") or (week_day == "viernes"):
    age = int(input("Edad:"))
    hour = int(input("Hora:"))

    if (age >= 18) and (hour >= 21):
        print("Puedes entrar a la discoteca")
    else:
        print("No puedes entrar a la discoteca")
else:
    print("Hoy no es fin de semana")