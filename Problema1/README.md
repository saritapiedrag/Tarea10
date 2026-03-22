## Análisis de la Solución

## Ventajas de la implementación

El uso de arreglos bidimensionales permite organizar con claridad las temperaturas que se pueden registrar para cada ciudad durante los 12 meses del año. Este formato facilita el acceso a los datos gracias a sus índices, lo que permite recorrerlos y procesarlos fácilmente.

La implementación mediante funciones modulares mejora significativamente la claridad del programa. Cada función tiene una responsabilidad específica (ingresar datos, calcular promedios, encontrar extremos, etc.), lo que hace que el código sea más fácil de entender, modificar y reutilizar en otros proyectos.

Además, esta organización favorece la escalabilidad, ya que el programa puede adaptarse fácilmente para trabajar con más ciudades o más datos sin necesidad de cambiar toda la lógica, sino solo algunos parámetros.

## Rendimiento de la solución

En términos de rendimiento, el programa es eficiente, ya que utiliza recorridos simples sobre la matriz de datos. Dado que estos valores son pequeños y fijos en este caso (5 × 12), el tiempo de ejecución es muy rápido y adecuado para aplicaciones de este tipo.

El uso de memoria también es bajo, ya que únicamente se almacena una matriz de tamaño reducido junto con algunas listas auxiliares para resultados.