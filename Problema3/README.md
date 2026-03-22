## Análisis de la Solución

## Ventajas de la implementación

El uso de arreglos bidimensionales permite representar de manera clara las ventas por sucursal y por día, facilitando el acceso y análisis de los datos. Esta estructura es ideal para manejar información tabular.

La modularización mediante funciones permite separar cada tipo de análisis (totales, patrones, pronóstico), haciendo que el código sea más organizado, reutilizable y fácil de entender.

Además, el sistema es escalable, ya que se pueden aumentar las sucursales o los días sin cambiar la lógica principal, solo ajustando los tamaños de los arreglos.

## Rendimiento de la solución

El programa tiene una complejidad aproximada de O(n × m), donde:

n = número de sucursales

m = número de días

Dado que los datos son limitados (10 × 30), el rendimiento es eficiente y el tiempo de ejecución es bajo.

El uso de memoria es moderado, ya que solo se almacena una matriz de datos y algunas listas auxiliares.