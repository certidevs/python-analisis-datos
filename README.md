# python-analisis-datos

Código, datos y prácticas del curso **Python para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los scripts y los cuadernos de cada
lección, ejecutables de principio a fin con los datos de Brújula, y algún extra
para practicar. **No sustituye al curso**: las explicaciones, las capturas y los
retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque son
grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Tu primer análisis | 4 | [`01-tu-primer-analisis`](01-tu-primer-analisis/) |
| 2. Valores, texto y decisiones | 4 | [`02-valores-texto-y-decisiones`](02-valores-texto-y-decisiones/) |
| 3. Colecciones y bucles | 5 | [`03-colecciones-y-bucles`](03-colecciones-y-bucles/) |
| 4. Funciones | 5 | [`04-funciones`](04-funciones/) |
| 5. Ficheros, API y fechas | 5 | [`05-ficheros-api-y-fechas`](05-ficheros-api-y-fechas/) |
| 6. El informe reproducible | 3 | [`06-informe-reproducible`](06-informe-reproducible/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Extras para practicar

Cada módulo termina con su carpeta `practicas/`: prácticas nuevas, distintas de
las de la lección, con el enunciado al principio y las comprobaciones al final que
fallan hasta que las resuelves. Su solución está en `soluciones/`.

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Tu primer análisis | [`practicas/`](01-tu-primer-analisis/practicas/) | [`chuleta.md`](01-tu-primer-analisis/chuleta.md) de pandas |
| 2. Valores, texto y decisiones | [`practicas/`](02-valores-texto-y-decisiones/practicas/) | [`chuleta.md`](02-valores-texto-y-decisiones/chuleta.md) de texto y condiciones |
| 3. Colecciones y bucles | [`practicas/`](03-colecciones-y-bucles/practicas/) | [`chuleta.md`](03-colecciones-y-bucles/chuleta.md) de colecciones |
| 4. Funciones | [`practicas/`](04-funciones/practicas/) | [`chuleta.md`](04-funciones/chuleta.md) de funciones y errores |
| 5. Ficheros, API y fechas | [`practicas/`](05-ficheros-api-y-fechas/practicas/) | [`plantillas/leer_datos.py`](05-ficheros-api-y-fechas/plantillas/leer_datos.py) |
| 6. El informe reproducible | [`practicas/`](06-informe-reproducible/practicas/) | [`chuleta.md`](06-informe-reproducible/chuleta.md) de NumPy y pandas, y [`plantillas/informe_semana.py`](06-informe-reproducible/plantillas/informe_semana.py) |

### Módulo 1. Tu primer análisis

| Lección | Carpeta | Qué lleva |
|---|---|---|
| El trabajo de un analista de datos | `01-el-trabajo-del-analista` | `categorias_semana.ipynb` |
| Instalar VS Code, uv y Python | `02-instalar-herramientas` | Solo las órdenes de instalación |
| Cuadernos de Jupyter paso a paso | `03-cuadernos-jupyter` | `cuadernos.ipynb` |
| Del CSV a la respuesta | `04-del-csv-a-la-respuesta` | `canales.ipynb` |

### Módulo 2. Valores, texto y decisiones

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Variables y números | `01-variables-y-numeros` | `variables.ipynb` |
| Texto: limpiar y dar formato | `02-texto-limpiar-y-formatear` | `textos.ipynb` |
| Decidir con if, elif y else | `03-condiciones-if` | `condiciones.ipynb` |
| Leer un mensaje de error | `04-leer-errores` | `errores.ipynb` |

### Módulo 3. Colecciones y bucles

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Listas | `01-listas` | `listas.ipynb` |
| Diccionarios | `02-diccionarios` | `diccionarios.ipynb` |
| Recorrer datos con for | `03-bucles-for` | `bucles.ipynb` |
| Comprensiones | `04-comprensiones` | `comprensiones.ipynb`, `practica.py` y `soluciones/` |
| Tuplas y conjuntos | `05-tuplas-y-conjuntos` | `conjuntos.ipynb` |

### Módulo 4. Funciones

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Funciones: un cálculo con nombre | `01-funciones` | `funciones.ipynb` |
| Parámetros, valores por defecto y tipos | `02-parametros-y-tipos` | `parametros.ipynb` |
| Ordenar con sorted, key y lambda | `03-ordenar-sorted-lambda` | `ordenar.ipynb` |
| Datos que fallan: try y except | `04-excepciones-try` | `excepciones.ipynb` |
| Tu propio módulo de indicadores | `05-modulo-propio` | `indicadores.py` y `modulo.ipynb` |

### Módulo 5. Ficheros, API y fechas

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Rutas de ficheros con pathlib | `01-rutas-pathlib` | `rutas.ipynb` |
| Leer y escribir CSV | `02-leer-y-escribir-csv` | `leer_csv.ipynb` |
| Fechas: leer, restar y agrupar por mes | `03-fechas-y-horas` | `fechas.ipynb` y `chuleta.md` |
| JSON: datos dentro de datos | `04-json` | `json.ipynb` |
| Pedir datos a una API | `05-api-http` | `api.ipynb` |

### Módulo 6. El informe reproducible

| Lección | Carpeta | Qué lleva |
|---|---|---|
| De listas a NumPy y pandas | `01-numpy-y-pandas` | `numpy_pandas.ipynb` |
| Guardar versiones con Git en VS Code | `02-git-y-vscode` | `informe.py` y las órdenes de Git |
| Pedir código a una IA y comprobarlo | `03-asistente-de-ia` | `asistente_ia.ipynb` |

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-tu-primer-analisis/04-del-csv-a-la-respuesta/canales.ipynb > /dev/null
```

Y los scripts, desde su carpeta:

```bash
cd 04-funciones/05-modulo-propio
uv run python indicadores.py
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado
  (`canales_semana.csv`, `importes.csv`, `pedidos_web.json`, `tasas_gbp.json`,
  `gasto_por_pedido.png`). Esos ficheros no están en el repositorio: `.gitignore`
  los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de
  error, y en el curso esas celdas fallan. Aquí el error se captura con `try` y
  `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala las
bibliotecas, descarga los datos y ejecuta todos los cuadernos y todos los scripts
del repositorio. Las prácticas, que se rellenan a mano, solo se comprueban de que
compilan; lo que se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con sus
plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.