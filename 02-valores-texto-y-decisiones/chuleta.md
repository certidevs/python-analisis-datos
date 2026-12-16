# Chuleta de texto, números y condiciones

## Los métodos de texto que más se usan

| Orden | Qué hace | Ejemplo |
|---|---|---|
| `texto.strip()` | Quita espacios de los extremos | `" VALENCIA ".strip()` |
| `texto.capitalize()` | Primera en mayúscula, el resto en minúscula | `"madrid".capitalize()` |
| `texto.upper()`, `texto.lower()` | Todo en mayúsculas o en minúsculas | `"Web".lower()` |
| `texto.replace(old, new)` | Cambia un trozo por otro | `"18,90".replace(",", ".")` |
| `texto.split(" ")` | Trocea el texto en una lista | `"Mapa plegable".split(" ")` |
| `"x" in texto` | True si el texto contiene `x` | `"Pirineos" in producto` |
| `len(texto)` | Cuántos caracteres tiene | `len("Web")` |

Los métodos no cambian el texto: devuelven otro. Si no guardas el resultado, la
variable sigue como estaba.

## De texto a número y de número a texto

| Orden | Entrada | Salida |
|---|---| `float("18.9")` | Texto | 18.9 |
| `int("3")` | Texto | 3 |
| `float(3)` | Número | 3.0 |
| `str(18.9)` | Número | `"18.9"` |
| `round(2.675, 2)` | Número | 2.67 |

## Los formatos de la f-string

| Formato | Qué escribe | Con 8716.56 |
|---|---|---|
| `{importe:.2f}` | Dos decimales | `8716.56` |
| `{importe:,.2f}` | Dos decimales y miles | `8,716.56` |
| `{proporcion:.1%}` | Porcentaje con un decimal | `18.5%` |
| `{producto:<24}` | Alineado a la izquierda en 24 | `Mapa    ` |
| `{importe:>10}` | Alineado a la derecha en 10 | `  8716.56` |
| `{producto=}` | Muestra el nombre y el valor | `producto='Mapa'` |

Para escribir como en España, cambia el punto por una coma al final:
`f"{importe:.2f}".replace(".", ",")`.

## Comparar y decidir

| Orden | Qué compara |
|---|---|
| `==`, `!=` | Igual o distinto |
| `<`, `<=`, `>`, `>=` | Mayor o menor; `>=` incluye el borde |
| `and`, `or`, `not` | Combinar condiciones |
| `x is None` | Si no hay dato, no si vale cero |
| `a if condicion else b` | La condición escrita en una línea |

En un `if`, `elif` y `else` el orden importa: la primera rama que se cumpla gana
y las demás no se miran. Escribe primero la regla que manda.

## Los números con cuidado

| Caso | Qué pasa | Cómo se escribe |
|---|---|---|
| `0.1 + 0.2` | No da 0.3 exacto | Compara con `round(...)`, no con `==` |
| Un descuento del 10 % | Se escribe `0.1`, no `10` | `precio * (1 - 0.1)` |
| Varios importes seguidos | Redondea una vez, al final | `round(a + b, 2)` |
| Cajas completas y sueltos | División entera y resto | `50 // 12`, `50 % 12` |
