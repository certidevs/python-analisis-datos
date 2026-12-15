# Fechas: leer, restar y agrupar por mes

Dos ficheros y una chuleta:

- `fechas.ipynb`: fechas escritas de dos maneras en la misma columna, los días
  entre la primera y la última compra, el día de la semana y el importe de cada
  mes.
- `chuleta.md`: los códigos de `strptime` y `strftime`, las operaciones de
  fechas y los argumentos de `open()` según el CSV que llegues.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout fechas.ipynb > /dev/null
```