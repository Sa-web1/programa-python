# Videoteca digital – Fase 5 (Evaluación Final POA)

**Curso:** Fundamentos de Programación (213022) – UNAD
**Problema:** 4 – Videoteca digital

## Descripción
El catálogo de una videoteca digital se guarda en una matriz con el formato:

```
[Título, Año de lanzamiento, Calificación (1 a 10), Género]
```

El programa cuenta cuántos títulos cumplen **al mismo tiempo**:

- Calificación **mayor o igual** al umbral definido (`UMBRAL_CALIFICACION = 8`)
- Año de lanzamiento **mayor o igual** al año límite (`ANIO_LIMITE = 2020`)

## Cómo ejecutarlo
Requiere Python 3.

```bash
python videoteca.py
```

## Salida esperada
```
Número total de títulos que cumplen ambos criterios: 4
```

## Estructura
| Elemento | Descripción |
|---|---|
| `catalogo` | Matriz con 8 títulos |
| `contar_titulos(matriz, umbral_calificacion, anio_limite)` | Función que recorre la matriz y devuelve la cantidad de títulos que cumplen ambos criterios |
| `main()` | Muestra el catálogo, los criterios y el total |
