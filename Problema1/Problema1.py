# ESTRUCTURA DE DATOS:
# Se usa una matriz (lista bidimensional):
# filas = ciudades (5)
# columnas = meses (12)
# temperaturas[ciudad][mes]


# Función para ingresar temperaturas
# Se crea una matriz vacía y se llena con las temperaturas ingresadas por el usuario para cada ciudad y mes.
def ingresar_temperaturas():
    # Crear matriz para almacenar temperaturas
    temperaturas = []

    # Ingresar temperaturas para cada ciudad y mes
    for i in range(5):
        ciudad = []
        print(f"\nCiudad {i+1}")
        for j in range(12):
            temp = float(input(f"Ingrese temperatura del mes {j+1}: "))
            ciudad.append(temp)
        temperaturas.append(ciudad)

    return temperaturas



# Función para calcular promedio anual
# Para cada ciudad, se calcula el promedio anual 
# sumando las temperaturas de los 12 meses y dividiendo por 12.
def calcular_promedios(temperaturas):
    promedios = []
    # Calcular promedio para cada ciudad y almacenar en la lista de promedios
    for ciudad in temperaturas:
        promedio = sum(ciudad) / len(ciudad)
        promedios.append(promedio)

    return promedios



# Función para obtener mes más caluroso y frío
# Para cada ciudad, se encuentra el mes con la temperatura máxima y el mes con la temperatura mínima,
# junto con sus respectivas temperaturas, y se almacena en la lista de resultados.
def extremos_por_ciudad(temperaturas):
    resultados = []

    # Para cada ciudad, encontrar el mes más caluroso y el más frío, junto con sus temperaturas
    for ciudad in temperaturas:
        max_temp = max(ciudad)
        min_temp = min(ciudad)

        mes_caluroso = ciudad.index(max_temp) + 1
        mes_frio = ciudad.index(min_temp) + 1

        resultados.append((mes_caluroso, max_temp, mes_frio, min_temp))

    return resultados



# Función para determinar mayor variación
# Para cada ciudad, se calcula la variación como la diferencia entre la temperatura máxima y mínima,
# y se almacena en la lista de variaciones. Luego, se encuentra la ciudad con la mayor variación y su valor, 
# y se devuelve esa información.
def mayor_variacion(temperaturas):
    variaciones = []

    # Para cada ciudad, calcular la variación (diferencia entre temperatura máxima y mínima) 
    # y almacenarla en la lista de variaciones
    for ciudad in temperaturas:
        variacion = max(ciudad) - min(ciudad)
        variaciones.append(variacion)

    # Encontrar la ciudad con la mayor variación y su valor
    mayor = max(variaciones)
    ciudad_mayor = variaciones.index(mayor) + 1

    return ciudad_mayor, mayor



# Función principal que ejecuta el programa (Para mayor facilidad por lo que encontré)
def main():
    temperaturas = ingresar_temperaturas()

    # Calcular promedios, extremos y mayor variación
    promedios = calcular_promedios(temperaturas)
    extremos = extremos_por_ciudad(temperaturas)
    ciudad_var, variacion = mayor_variacion(temperaturas)

    # Imprimir resultados
    print("\n--- RESULTADOS ---")

    for i in range(5):
        print(f"\nCiudad {i+1}")
        print(f"Promedio anual: {promedios[i]:.2f}")
        print(f"Mes más caluroso: {extremos[i][0]} ({extremos[i][1]}°)")
        print(f"Mes más frío: {extremos[i][2]} ({extremos[i][3]}°)")

    # Imprimir ciudad con mayor variación
    print(f"\nCiudad con mayor variación: Ciudad {ciudad_var}")
    print(f"Variación: {variacion:.2f}°")


# Ejecutar programa
main()