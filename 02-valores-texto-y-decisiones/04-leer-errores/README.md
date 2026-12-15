# Leer un mensaje de error

`errores.ipynb`: cinco errores de verdad, `NameError`, `TypeError`,
`ValueError`, `SyntaxError` y `ZeroDivisionError`, y el error que no avisa, cuando
el resultado sale mal sin ningún mensaje.

Cada error se captura con `try` y `except` para que el cuaderno llegue al final.
En el curso esas celdas fallan a propósito.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout errores.ipynb > /dev/null
```