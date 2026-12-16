# Prácticas del módulo 6

Dos prácticas nuevas para cerrar el módulo: los indicadores de los dos años con
pandas y las comprobaciones que hay que hacerle al código que escribe un
asistente.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | El cuadro de mandos de los dos años, y que los grupos sumen el total |
| `practica_2.py` | Encontrar el fallo de una función y escribirla bien |

El enunciado está al principio de cada fichero y las comprobaciones, al final.
Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

```bash
uv run python 06-informe-reproducible/practicas/practica_1.py
uv run python 06-informe-reproducible/practicas/practica_2.py
```

La primera lee los 12.638 registros de `datos/ventas.csv` y tarda unos segundos.
La solución de cada una está en `soluciones/`.

Para montar tu informe, en [`../plantillas/informe_semana.py`](../plantillas/informe_semana.py)
tienes el esqueleto ya funcionando, con Git de por medio en la lección
[`02-git-y-vscode`](../02-git-y-vscode/).
