# Prácticas del módulo 5

Tres prácticas nuevas con los datos de Brújula, para fijar rutas, ficheros,
fechas y JSON.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | El inventario de la carpeta `datos` y un resumen escrito en CSV |
| `practica_2.py` | Los dos años de ventas, por trimestre y por día de la semana |
| `practica_3.py` | Las opiniones por canal, guardadas en un JSON |

El enunciado está al principio de cada fichero y las comprobaciones, al final.
Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

```bash
uv run python 05-ficheros-api-y-fechas/practicas/practica_1.py
uv run python 05-ficheros-api-y-fechas/practicas/practica_2.py
uv run python 05-ficheros-api-y-fechas/practicas/practica_3.py
```

La segunda tarda unos segundos: recorre 12.638 filas. La solución de cada una está
en `soluciones/`.

Para no volver a escribir la lectura de estos ficheros, en
[`../plantillas/leer_datos.py`](../plantillas/leer_datos.py) tienes las utilidades
ya hechas, listas para copiar a tu proyecto.
