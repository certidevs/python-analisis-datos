# Chuleta de fechas y formatos

## Códigos de `strptime` y `strftime`

| Código | Qué es | Ejemplo |
|---|---|---|
| `%d` | Día con dos cifras | `08` |
| `%m` | Mes con dos cifras | `09` |
| `%Y` | Año de cuatro cifras | `2025` |
| `%y` | Año de dos cifras | `25` |
| `%H` | Hora, de 00 a 23 | `09` |
| `%M` | Minutos | `53` |
| `%S` | Segundos | `07` |
| `%j` | Día del año | `189` |
| `%B` | Mes escrito | `septiembre` |
| `%a` | Día de la semana abreviado | `lun` |

## Las operaciones que más se usan

| Orden | Qué hace | Resultado |
|---|---|---|
| `datetime.strptime(texto, formato)` | Texto a fecha y hora | `datetime` |
| `fecha.date()` | Quita la hora | `date` |
| `fecha.strftime(formato)` | Fecha a texto | `str` |
| `ultima - primera` | Resta dos fechas | `timedelta` |
| `(ultima - primera).days` | Días entre dos fechas | `int` |
| `fecha.weekday()` | Día de la semana, 0 es el lunes | `int` |
| `fecha.year`, `fecha.month` | Partes de la fecha | `int` |

## Abrir un CSV que llega de fuera

| Situación | Argumento de `open()` | Argumento de `DictReader` |
|---|---|---|
| CSV normal, generado por el proyecto | `encoding="utf-8"` | coma, sin indicar nada |
| CSV con marca invisible al principio | `encoding="utf-8-sig"` | coma, sin indicar nada |
| Exportación separada por punto y coma | `encoding="utf-8-sig"` | `delimiter=";"` |

## Comprobar el orden de una columna de fechas

Un mes no pasa de 12. Si alguna fecha tiene un primer número mayor que 12, ese
número es el día y la columna va con el día primero:

```python
dias = [int(fila["Fecha "][:2]) for fila in filas if "/" in fila["Fecha "]]
print(sum(dia > 12 for dia in dias), "fechas con el día primero")
```
