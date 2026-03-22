
# ESTRUCTURA DE DATOS:
# ventas[sucursal][dia]
# 10 sucursales × 30 días


# Ingresar datos
# Se crea una lista vacía y se llena con las ventas ingresadas por el usuario para cada sucursal y día.
def ingresar_ventas():
    ventas = []

    for i in range(10):
        sucursal = []
        print(f"\nSucursal {i+1}")
        for j in range(30):
            venta = float(input(f"Día {j+1}: "))
            sucursal.append(venta)
        ventas.append(sucursal)

    return ventas



# Total por sucursal
# Para cada sucursal, se suman las ventas de los 30 días y 
# se almacena el total en una lista que luego se devuelve.
def total_por_sucursal(ventas):
    totales = []
    # Calcular el total de ventas por sucursal sumando las ventas de los 30 días para cada sucursal
    for sucursal in ventas:
        totales.append(sum(sucursal))
    return totales



# Total por día
# Para cada día, se suman las ventas de las 10 sucursales y 
# se almacena el total en una lista que luego se devuelve.
def total_por_dia(ventas):
    totales = []
    # Calcular el total de ventas por día sumando las ventas 
    # de las 10 sucursales para cada uno de los 30 días
    for dia in range(30):
        suma = 0
        for sucursal in range(10):
            suma += ventas[sucursal][dia]
        totales.append(suma)

    return totales



# Mejor sucursal
# Se encuentra el valor máximo en la lista de totales por sucursal y 
# se devuelve el índice de la sucursal con ese valor, junto con el valor máximo.
def mejor_sucursal(totales_sucursales):
    max_venta = max(totales_sucursales)
    indice = totales_sucursales.index(max_venta)
    return indice + 1, max_venta



# Análisis de patrones (por semanas)
# Para cada día de la semana (7 días), 
# se suman las ventas de ese día para todas las sucursales y 
# se cuenta cuántas veces se ha registrado ese día. Luego, 
# se calcula el promedio de ventas para cada día de la semana dividiendo la suma total por el conteo. 
# Finalmente, se encuentra el día de la semana con el mayor promedio y 
# se devuelve esa información junto con los promedios calculados.
def patrones_ventas(ventas):
    # Promedio por día de la semana (7 días)
    dias_semana = [0]*7
    conteo = [0]*7

    for i in range(10):
        for j in range(30):
            dia_sem = j % 7
            dias_semana[dia_sem] += ventas[i][j]
            conteo[dia_sem] += 1

    promedios = [dias_semana[i]/conteo[i] for i in range(7)]

    mejor_dia = promedios.index(max(promedios)) + 1
    return promedios, mejor_dia



# Pronóstico simple (promedio)
# Se calcula el promedio de ventas por día sumando todas las ventas y 
# dividiendo por el número total de días (10 sucursales × 30 días).
def pronostico(ventas):
    total = 0
    count = 0

    for sucursal in ventas:
        total += sum(sucursal)
        count += len(sucursal)

    promedio = total / count

    # Pronóstico: mismo promedio para 30 días
    return promedio * 30



# Función principal
def main():
    ventas = ingresar_ventas()
    # Se calculan los totales por sucursal, por día, la mejor sucursal, 
    # los promedios por día de la semana y el pronóstico para el próximo mes.
    totales_suc = total_por_sucursal(ventas)
    totales_dia = total_por_dia(ventas)
    mejor, valor = mejor_sucursal(totales_suc)
    promedios_semana, mejor_dia = patrones_ventas(ventas)
    pron = pronostico(ventas)

    # Se muestran los resultados obtenidos en cada análisis.
    print("\n--- RESULTADOS ---")

    print("\nTotal por sucursal:")
    for i, t in enumerate(totales_suc):
        print(f"Sucursal {i+1}: {t}")

    print(f"\nMejor sucursal: {mejor} con ventas {valor}")

    print("\nTotal por día:")
    print(totales_dia)

    print("\nPromedio por día de la semana:")
    print(promedios_semana)
    print(f"Mejor día de la semana: {mejor_dia}")

    print(f"\nPronóstico próximo mes: {pron:.2f}")


main()