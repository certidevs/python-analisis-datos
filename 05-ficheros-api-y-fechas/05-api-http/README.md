# Pedir datos a una API

`api.ipynb`: una petición con `requests`, sus parámetros y su `timeout`, el
código de estado, la tasa que falta el fin de semana, un error real de la API con
`raise_for_status()` y el guardado de la respuesta en `tasas_gbp.json`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout api.ipynb > /dev/null
```

La primera ejecución pide los datos a internet y guarda `tasas_gbp.json` en esta
carpeta; las siguientes leen el fichero y no repiten la petición. Si no hay
conexión, el cuaderno lo escribe y llega al final.