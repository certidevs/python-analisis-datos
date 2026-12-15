# Módulo 5. Ficheros, API y fechas

Datos que llegan de fuera: rutas, CSV con sus defectos, fechas escritas de dos
maneras, JSON anidado y una petición a un servicio por internet.

| Lección | Carpeta |
|---|---|
| Rutas de ficheros con pathlib | [`01-rutas-pathlib`](01-rutas-pathlib/) |
| Leer y escribir CSV | [`02-leer-y-escribir-csv`](02-leer-y-escribir-csv/) |
| Fechas: leer, restar y agrupar por mes | [`03-fechas-y-horas`](03-fechas-y-horas/) |
| JSON: datos dentro de datos | [`04-json`](04-json/) |
| Pedir datos a una API | [`05-api-http`](05-api-http/) |

Los cinco cuadernos necesitan los datos descargados:
`uv run python datos/descargar.py`.

En este repositorio los datos están dos niveles arriba de cada lección, así que
las rutas empiezan por `../../datos`. En tu proyecto la carpeta `datos` está al
lado del cuaderno.

Los ficheros que generan los cuadernos (`importes.csv`, `pedidos_web.json`,
`tasas_gbp.json`, la carpeta `informes`) no se suben: se crean al ejecutarlos.