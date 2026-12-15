# Variables y números

`variables.ipynb`: precio, unidades y descuento guardados con nombre, cajas
completas con `//`, el redondeo hecho una sola vez y el descuento escrito como
`10` por error.

No usa los datos de Brújula: todos los valores se escriben a mano.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout variables.ipynb > /dev/null
```