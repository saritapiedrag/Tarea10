
# ESTRUCTURA DE DATOS:
# Usamos una lista de listas:
# inventario[i] = [codigo, nombre, precio, stock]


# Función para ingresar productos
# Se crea una lista vacía y se llena con los datos ingresados por el usuario para cada producto,
# incluyendo código, nombre, precio y cantidad en stock.
def ingresar_productos():
    inventario = []

    # Ingresar datos para 50 productos
    for i in range(50):
        print(f"\nProducto {i+1}")
        codigo = input("Código: ")
        nombre = input("Nombre: ")
        precio = float(input("Precio: "))
        stock = int(input("Cantidad en stock: "))

        # Agregar producto al inventario
        inventario.append([codigo, nombre, precio, stock])

    return inventario



# Buscar por código
# Para cada producto en el inventario, se compara su código con el código buscado. 
# Si se encuentra una coincidencia, se devuelve el producto completo. 
# Si no se encuentra ningún producto con ese código, se devuelve None.
def buscar_por_codigo(inventario, codigo):
    for producto in inventario:
        if producto[0] == codigo:
            return producto
    return None



# Buscar por nombre
# Para cada producto en el inventario, se verifica si el nombre del producto contiene 
# la cadena de búsqueda (ignorando mayúsculas).
# Si se encuentra una coincidencia, se agrega el producto a la lista de resultados.
def buscar_por_nombre(inventario, nombre):
    resultados = []
    # Comparar cada producto con el nombre buscado y agregar a resultados si coincide (ignorando mayúsculas)
    for producto in inventario:
        if nombre.lower() in producto[1].lower():
            resultados.append(producto)
    return resultados



# Actualizar stock por venta
# Para cada producto en el inventario, se compara su código con el código de la venta.
# Si se encuentra una coincidencia, se verifica si hay suficiente stock para la cantidad vendida. 
# Si no se encuentra ningún producto con ese código, se devuelve False.
def realizar_venta(inventario, codigo, cantidad):
    # Buscar el producto por código y actualizar su stock si la venta es posible
    for producto in inventario:
        if producto[0] == codigo:
            # Verificar si hay suficiente stock para la venta
            # Si hay suficiente stock, se actualiza el stock restando la cantidad vendida y se devuelve True. 
            if producto[3] >= cantidad:
                producto[3] -= cantidad
                return True
            #Si no hay suficiente stock, se devuelve False. 
            else:
                return False
    return False



# Productos con stock bajo
# Para cada producto en el inventario, se verifica si su cantidad en stock es menor a 5.
# Si es así, se agrega el producto a la lista de productos con stock bajo, que luego se devuelve.
def stock_bajo(inventario):
    bajos = []
    for producto in inventario:
        if producto[3] < 5:
            bajos.append(producto)
    return bajos



# Valor total del inventario
# Para cada producto en el inventario, se calcula su valor multiplicando su precio por su cantidad en stock,
# y se suma al total. Al final, se devuelve el valor total del inventario.
def valor_total(inventario):
    total = 0
    # Calcular el valor total del inventario sumando el valor de cada producto (precio * stock)
    for producto in inventario:
        total += producto[2] * producto[3]
    return total



# Función principal
def main():
    inventario = ingresar_productos()

    # Ejemplo de uso
    codigo = input("\nBuscar producto por código: ")
    producto = buscar_por_codigo(inventario, codigo)

    # Si se encuentra el producto, se muestra su información; de lo contrario, se indica que no se encontró.
    if producto:
        print("Producto encontrado:", producto)
    else:
        print("No encontrado")

    #Se muestra el valor total del inventario y la lista de productos con stock bajo.
    print("\nValor total del inventario:", valor_total(inventario))

    print("\nProductos con stock bajo:")
    for p in stock_bajo(inventario):
        print(p)


main()