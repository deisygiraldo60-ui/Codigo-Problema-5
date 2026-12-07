# PROBLEMA 5: CONTROL DE HORAS TRABAJADAS

# 1. Crear la matriz con los recursos y las horas trabajadas
# Formato: Nombre, Lunes, Martes, Miercoles, Jueves, Viernes

recursos = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura", 7, 8, 8, 8, 7],
    ["Andres", 9, 9, 9, 9, 9],
    ["Maria", 8, 7, 8, 7, 8]
]


# 2. Funcion para calcular el total de horas
# y clasificar la jornada laboral

def calcular_jornada(recurso):

    # Sumar las horas trabajadas de lunes a viernes
    total_horas = sum(recurso[1:])

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# 3. Mostrar los resultados

print("========== CONTROL DE HORAS SEMANALES ==========")
print("------------------------------------------------")

for recurso in recursos:

    # Obtener el nombre del recurso
    nombre = recurso[0]

    # Calcular el total y la clasificacion
    total, clasificacion = calcular_jornada(recurso)

    # Mostrar los resultados
    print("Nombre del recurso:", nombre)
    print("Total de horas trabajadas:", total)
    print("Clasificacion de jornada:", clasificacion)
    print("------------------------------------------------")

