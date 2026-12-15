# De listas a NumPy y pandas

`numpy_pandas.ipynb`: el importe de cada categoría en los dos años calculado con
un bucle, con NumPy y con pandas, con su `assert` de que las tres coinciden, la
medición con `%timeit`, el `DataFrame` y la `Series`, y el `KeyError` de una
columna mal escrita.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout numpy_pandas.ipynb > /dev/null
```

Es la lección más lenta de ejecutar: recorre 12.638 filas varias veces y además
mide tiempos con `%timeit`.