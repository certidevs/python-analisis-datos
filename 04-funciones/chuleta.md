# Chuleta de funciones, orden y errores

## Escribir una función

| Cosa | Cómo se escribe |
|---|---|
| Definirla | `def importe_venta(unidades, precio, descuento):` |
| Documentarla | La línea entre comillas triples, justo debajo del `def` |
| Devolver un valor | `return unidades * precio * (1 - descuento)` |
| Devolver dos valores | `return total, envio` y se recogen con `total, envio = f(x)` |
| Valor por defecto | `def envio(importe, umbral=60.0, tarifa=4.95):` |
| Anotación de tipo | `def envio(importe: float, umbral: float = 60.0) -> float:` |
| Probarla | `assert round(f(2, 25.9), 2) == 46.62` |

`print` enseña, `return` entrega. Una función que solo imprime devuelve `None` y
no se puede seguir usando en un cálculo.

## Llamar a una función

| Caso | Cómo se llama |
|---|---|
| Por posición | `envio(46.62, 40)` |
| Por nombre | `envio(46.62, tarifa=3.5)` |
| Con el valor por defecto | `envio(46.62)` |
| Desde otro fichero | `import indicadores` y `indicadores.envio(46.62)` |
| Solo una cosa del módulo | `from indicadores import coste_envio` |
| Que se ejecute al lanzarlo | El bloque `if __name__ == "__main__":` |

Una lista como valor por defecto se comparte entre llamadas. Se escribe
`registro=None` y, dentro, `if registro is None: registro = []`.

## Ordenar

| Orden | Qué hace |
|---|---|
| `sorted(lista)` | Lista nueva ordenada; la original no se toca |
| `lista.sort()` | Ordena la lista y devuelve `None` |
| `sorted(lista, reverse=True)` | De mayor a menor |
| `sorted(pares, key=lambda par: par[1])` | Ordena por el valor de cada tupla |
| `sorted(ventas, key=lambda v: (v["categoria"], -v["importe"]))` | Dos criterios a la vez |
| `max(pares, key=lambda par: par[1])` | El mayor según ese criterio |
| `min(pares, key=lambda par: par[1])` | El menor según ese criterio |

Un `lambda` es una función de una línea: `lambda par: par[1]`. Si el cálculo es
largo, escríbelo con `def` y pásalo por nombre.

## Capturar errores

| Error | Cuándo sale |
|---|---|
| `NameError` | Usas un nombre que no existe |
| `TypeError` | Mezclas tipos, como texto con número |
| `ValueError` | El valor no tiene la forma que esperas, `"18,90"` a `float` |
| `KeyError` | La clave no está en el diccionario |
| `IndexError` | Pides una posición que no existe |
| `ZeroDivisionError` | Divides entre cero |
| `FileNotFoundError` | La ruta no lleva a ningún fichero |
| `AttributeError` | El tipo no tiene ese método |

| Cosa | Cómo se escribe |
|---|---|
| Capturar uno | `try: ... except ValueError as error:` |
| Capturar dos | `except (ValueError, KeyError):` |
| Capturar todo | `except Exception as error:` (nunca `except:` a secas) |
| Avisar tú del problema | `raise ValueError("El descuento va entre 0 y 1")` |
| El tipo del error | `type(error).__name__` |

Un `try` dentro del bucle deja que el recorrido termine: la fila mala se aparta y
las buenas se siguen sumando.

## Tipos más usados

| Tipo | Se escribe | Se comprueba con |
|---|---|---|
| `int` | `3` | `isinstance(3, int)` |
| `float` | `3.0` | `isinstance(3.0, float)` |
| `str` | `"Web"` | `isinstance("Web", str)` |
| `bool` | `True` | `isinstance(True, bool)` |
| `list` | `[1, 2]` | `isinstance([1], list)` |
| `dict` | `{"a": 1}` | `isinstance({}, dict)` |
| `tuple` | `(1, "a")` | `isinstance((1,), tuple)` |
| `set` | `{1, 2}` | `isinstance({1}, set)` |

Las anotaciones de tipo ayudan a leer el código y a que el editor avise; Python no
las comprueba al ejecutar.
