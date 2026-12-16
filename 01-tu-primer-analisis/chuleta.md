# Chuleta de pandas para el primer análisis

Las órdenes que se usan en el módulo 1, en el orden en que aparecen en un
análisis. Todas suponen que ya has hecho `import pandas as pd`.

## Leer y mirar

| Orden | Qué hace |
|---|---|
| `pd.read_csv("datos/ventas.csv")` | Lee el fichero y devuelve un `DataFrame` |
| `ventas.shape` | Filas y columnas, como una tupla |
| `ventas.head()` | Las cinco primeras filas |
| `ventas.info()` | Columnas, tipo de dato y cuántos valores no faltan |
| `ventas["importe"]` | Una columna, como una `Series` |
| `ventas[["producto", "importe"]]` | Varias columnas, con dobles corchetes |
| `list(ventas.columns)` | Cómo se llaman de verdad las columnas |

## Calcular

| Orden | Qué hace |
|---|---|
| `ventas["importe"].sum()` | Suma la columna |
| `ventas["importe"].mean()` | Media de la columna |
| `ventas["pedido_id"].nunique()` | Cuántos valores distintos hay |
| `ventas.groupby("canal")["importe"].sum()` | Suma por grupo |
| `ventas.groupby("canal").agg(...)` | Varias cuentas a la vez por grupo |
| `tabla.sort_values("importe", ascending=False)` | Ordena; sin `ascending` es alfabético |
| `tabla.round(2)` | Redondea para mostrar, no para calcular |

## Guardar y dibujar

| Orden | Qué hace |
|---|---|
| `tabla.to_csv("resumen.csv", index=False)` | Escribe la tabla sin el índice |
| `serie.plot.barh()` | Gráfico de barras horizontales |
| `plt.savefig("grafico.png", bbox_inches="tight")` | Guarda el gráfico en un fichero |
| `plt.show()` | Muestra el gráfico en el cuaderno |

## Agrupar y calcular varias cosas

Es la forma que más se repite en el módulo:

```python
canales = ventas.groupby("canal").agg(
    pedidos=("pedido_id", "nunique"),
    importe=("importe", "sum"),
)
canales["por_pedido"] = canales["importe"] / canales["pedidos"]
```

Cada columna nueva se calcula a partir de las que ya hay, y se redondea al
mostrar o al guardar, nunca en medio del cálculo.
