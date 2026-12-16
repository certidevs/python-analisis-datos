# Plantillas del módulo 5

Ficheros para copiar a tu proyecto y no volver a escribirlos:

- `leer_datos.py`: leer y escribir CSV con separador y codificación, importes que
  llegan como texto y fechas de dos formatos. Se ejecuta y enseña lo que hace con
  los datos del repositorio:

```bash
uv run python 05-ficheros-api-y-fechas/plantillas/leer_datos.py
```

Para usarla en tu proyecto, copia el fichero a la carpeta de tu código e impórtala
desde tus scripts:

```python
from leer_datos import fecha_a_date, importe_a_numero, leer_csv
```
