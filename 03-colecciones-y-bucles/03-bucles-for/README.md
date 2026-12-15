# Recorrer datos con for

`bucles.ipynb`: las 141 ventas de la semana en una lista de diccionarios, un
acumulador para el total, un `if` para contar las filas de la app, la venta mayor
y el agrupado por categoría escrito a mano.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout bucles.ipynb > /dev/null
```

Al final hay dos bucles que dan un número equivocado a propósito, para ver cómo
fallan sin mostrar ningún mensaje.