# Chuleta de NumPy y pandas

## Del bucle al array

| Orden | Qué hace | Con una lista `[46.5, 13.5]` |
|---|---|---|
| `np.array(lista)` | Lista a array | `array([46.5, 13.5])` |
| `lista * 2` | Repite la lista | `[46.5, 13.5, 46.5, 13.5]` |
| `array * 2` | Multiplica todo | `array([93. 27.])` |
| `serie.to_numpy()` | Una columna a array | |
| `importes.sum()` | Suma todo | `60.0` |
| `importes.mean()`, `.max()`, `.min()` | Cuentas de todo el array | |
| `importes > 100` | Máscara: un `True` por fila | `[False, False]` |
| `(importes > 100).sum()` | Cuántas filas cumplen | `0` |
| `importes[categorias == "Ropa"]` | Deja solo las que cumplen | |
| `np.unique(categorias)` | Los valores distintos, ordenados | |

## Las órdenes de pandas que más se usan

| Orden | Qué hace |
|---|---|
| `pd.read_csv(ruta)` | El fichero a `DataFrame` |
| `ventas.info()` | Columnas, tipos y cuántos valores faltan |
| `list(ventas.columns)` | Cómo se llaman de verdad, antes de un `KeyError` |
| `ventas["importe"]` | Una `Series`: una columna |
| `ventas[["producto", "importe"]]` | Un `DataFrame`: dos columnas |
| `ventas[ventas["canal"] == "App"]` | Filtra con una máscara |
| `ventas.groupby("categoria")["importe"].sum()` | Suma por grupo |
| `ventas.groupby("canal").agg(...)` | Varias cuentas por grupo |
| `tabla.sort_values("importe", ascending=False)` | Ordena |
| `tabla.round(2)` | Redondea para mostrar |
| `tabla.head()` | Las primeras filas |
| `tabla.to_csv("resumen.csv", index=False)` | Escribe el resultado |

## Medir cuánto tarda

En el cuaderno, no en un script:

| Orden | Qué hace |
|---|---|
| `%timeit total_con_bucle(filas)` | Tiempo medio de esa llamada |
| `%xmode Minimal` | Mensajes de error más cortos |

Un `assert` entre las tres formas de calcular es la comprobación que cierra la
cuenta: si el bucle, NumPy y pandas no dan el mismo número, el que falla es el
cálculo, no el fichero.

```python
con_bucle = total_con_bucle(filas)
con_pandas = total_con_pandas(ventas).to_dict()
assert con_bucle == con_pandas
```

## Cuándo basta con Python

| Caso | Qué conviene |
|---|---|
| Cientos de filas y una cuenta sencilla | Un bucle y `get()`, sin bibliotecas |
| Miles de filas, columnas y agrupaciones | pandas |
| Operar con toda una columna a la vez | NumPy |
| Escribir un informe que se repite | Funciones, `assert` y el resultado a fichero |
