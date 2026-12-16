# Prácticas del módulo 1

Dos análisis nuevos con los datos de Brújula, para practicar lo del módulo: leer
el fichero, agrupar, ordenar y guardar el resultado.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | La semana, día a día, escrita en un CSV |
| `practica_2.py` | El ranking de productos y su gráfico |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone `raise NotImplementedError`
y ejecuta la práctica:

```bash
uv run python 01-tu-primer-analisis/practicas/practica_1.py
uv run python 01-tu-primer-analisis/practicas/practica_2.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también se
puede ejecutar:

```bash
uv run python 01-tu-primer-analisis/practicas/soluciones/practica_1_resuelta.py
```

Las dos escriben ficheros aquí al lado (`resumen_dias.csv`,
`productos_top.csv` y `productos_top.png`). No se suben al repositorio.
