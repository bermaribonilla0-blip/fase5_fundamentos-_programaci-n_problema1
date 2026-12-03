# PROBLEMA 1 - FASE 5
# Evaluacion del nivel de compromiso de clientes

# 1. Crear la matriz con los datos de los clientes
# Formato: [ID, Duracion en segundos, Numero de clics]

sesiones = [
    [101, 240, 12],
    [102, 40, 2],
    [103, 120, 5],
    [104, 200, 4],
    [105, 50, 9]
]

# 2. Funcion para clasificar el nivel de compromiso

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# 3. Mostrar el informe de resultados

print("======================================")
print(" INFORME DE COMPROMISO DE CLIENTES")
print("======================================")

print("ID CLIENTE       NIVEL DE COMPROMISO")
print("--------------------------------------")

# 4. Recorrer la matriz utilizando un ciclo for

for cliente in sesiones:

    id_cliente = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    # Llamar a la funcion de clasificacion
    resultado = clasificar_compromiso(duracion, clics)

    # Mostrar los resultados
    print(f"{id_cliente}              {resultado}")

print("--------------------------------------")
print("Proceso finalizado correctamente.")
 
