# Chuleta de colecciones

## Cuál usar

| Colección | Se escribe | Sirve para | No sirve para |
|---|---|---|---|
| Lista | `[1, 2, 3]` | Valores en orden, con posiciones | Buscar por nombre |
| Diccionario | `{"producto": "Mapa"}` | Datos con nombre | Ordenar por posición |
| Conjunto | `{"Mapa", "Bota"}` | Contar lo distinto y comparar | Conservar el orden ni las posiciones |
| Tupla | `("Web", "Ropa")` | Valores que no cambian, y claves | Cambiar un valor suelto |

## Operaciones de lista

| Orden | Qué hace | Con `[1479.52, 1176.08]` |
|---|---|---|
| `lista[0]`, `lista[-1]` | El primero y el último | `1479.52` |
| `lista[1:4]` | Un trozo, sin el último | `[]` si se pasa |
| `len(lista)` | Cuántos hay | `2` |
| `lista.append(x)` | Añade al final | cambia la lista |
| `lista.index(x)` | En qué posición está | `0` |
| `x in lista` | True si está | `True` |
| `sum(lista)`, `max(lista)`, `min(lista)` | Cuentas rápidas | `2655.6` |
| `sorted(lista, reverse=True)` | Lista nueva ordenada | no toca la original |
| `lista.copy()` | Una copia de verdad | sin `copy()` se comparte |

## Operaciones de diccionario

| Orden | Qué hace |
|---|---|
| `datos["producto"]` | El valor; si no existe, da `KeyError` |
| `datos.get("producto")` | El valor, o `None` si no está |
| `datos.get("producto", 0)` | El valor, o el valor que le indiques |
| `"producto" in datos` | True si la clave existe |
| `datos["nueva"] = x` | Añade o cambia una clave |
| `datos.items()` | Pares clave y valor, para recorrer |
| `datos.keys()`, `datos.values()` | Las claves o los valores |
| `dict(venta)` | Una copia |

Acumular con `get()` es el patrón que más se repite:

```python
por_categoria = {}
for venta in ventas:
    categoria = venta["categoria"]
    por_categoria[categoria] = por_categoria.get(categoria, 0) + venta["importe"]
```

## Operaciones de conjunto y de tupla

| Orden | Qué hace |
|---|---|
| `{v["ciudad"] for v in ventas}` | Conjunto con comprensión |
| `set(listas)` | Lista a conjunto, sin repetidos |
| `a & b`, `a \| b`, `a - b` | Intersección, unión y diferencia |
| `len(conjunto)` | Cuántos hay, sin repetir |
| `sorted(conjunto)` | Para imprimirlo en orden |
| `clave = ("Web", "Ropa")` | Tupla, se puede usar como clave |
| `canal, categoria = clave` | Se desarrolla en dos nombres |

Un conjunto no tiene posiciones: `conjunto[0]` da `TypeError`. Para imprimirlo,
pásalo por `sorted()`.

## Comprender o no

| Caso | Cómo se escribe |
|---|---|
| Transformar cada fila | `[f(venta) for venta in ventas]` |
| Filtrar | `[venta for venta in ventas if venta["canal"] == "App"]` |
| Elegir entre dos valores | `[a if condicion else b for venta in ventas]` |
| Un diccionario | `{venta["producto"]: venta["precio"] for venta in ventas}` |
| Acumular con condiciones y contadores | Mejor un bucle con `get()` |
