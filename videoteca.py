# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 4: Videoteca digital

Descripción:
    Una videoteca digital almacena su catálogo en una matriz con el formato:
        [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    El programa cuenta cuántos títulos cumplen AL MISMO TIEMPO:
        - Calificación mayor o igual a un umbral definido, y
        - Año de lanzamiento mayor o igual a un año límite establecido.
"""

# ---------------------------------------------------------------
# Criterios de popularidad y actualidad (constantes del programa)
# ---------------------------------------------------------------
UMBRAL_CALIFICACION = 8   # calificación mínima aceptada (1 a 10)
ANIO_LIMITE = 2020        # año de lanzamiento mínimo aceptado

# ---------------------------------------------------------------
# Datos iniciales: matriz con 8 títulos (el mínimo pedido es 7)
# Cada fila: [Título, Año de lanzamiento, Calificación, Género]
# ---------------------------------------------------------------
catalogo = [
    ["Oppenheimer",     2023, 9, "Drama"],
    ["Barbie",          2023, 7, "Comedia"],
    ["Dune: Parte Dos", 2024, 9, "Ciencia ficción"],
    ["Titanic",         1997, 8, "Romance"],
    ["Coco",            2017, 9, "Animación"],
    ["Encanto",         2021, 8, "Animación"],
    ["Tenet",           2020, 7, "Acción"],
    ["Soul",            2020, 8, "Animación"],
]


# ---------------------------------------------------------------
# Módulo (función) principal
# ---------------------------------------------------------------
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta los títulos que cumplen
    simultáneamente los dos criterios.

    Parámetros:
        matriz (list): catálogo con filas [Título, Año, Calificación, Género]
        umbral_calificacion (int): calificación mínima (>=)
        anio_limite (int): año de lanzamiento mínimo (>=)

    Retorna:
        int: cantidad de títulos que cumplen ambos criterios
    """
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador = contador + 1
    return contador


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    print("=" * 62)
    print("        VIDEOTECA DIGITAL - CATÁLOGO DE TÍTULOS")
    print("=" * 62)
    print(f"{'Título':<18}{'Año':>6}{'Calif.':>8}   {'Género':<16}")
    print("-" * 62)
    for fila in catalogo:
        print(f"{fila[0]:<18}{fila[1]:>6}{fila[2]:>8}   {fila[3]:<16}")
    print("-" * 62)

    print("Criterios de búsqueda:")
    print(f"  - Calificación mayor o igual a {UMBRAL_CALIFICACION}")
    print(f"  - Año de lanzamiento mayor o igual a {ANIO_LIMITE}")
    print("-" * 62)

    total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

    print(f"Número total de títulos que cumplen ambos criterios: {total}")
    print("=" * 62)


if __name__ == "__main__":
    main()
