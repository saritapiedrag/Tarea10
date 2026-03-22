## Análisis de la Solución

## Ventajas de la implementación
El uso de arreglos permite almacenar todos los productos de forma estructurada y accesible. Cada producto se maneja como una unidad dentro del inventario, lo que facilita su manipulación.

La implementación con funciones modulares mejora la organización del código, ya que cada operación (búsqueda, venta, cálculo, etc.) está separada. Esto permite reutilizar funciones y facilita la comprensión del sistema.

Además, el sistema es flexible, ya que se pueden añadir más funcionalidades (como eliminar productos o actualizar precios) sin modificar toda la estructura del programa.

## Rendimiento de la solución
El rendimiento es adecuado para un inventario pequeño o mediano. La mayoría de las operaciones utilizan recorridos lineales, con una complejidad aproximada de O(n), donde n es el número de productos.

Dado que el sistema maneja 50 productos, el tiempo de ejecución es rápido y no representa un problema en términos de eficiencia.

El uso de memoria es bajo, ya que solo se almacena una lista de productos con datos básicos.