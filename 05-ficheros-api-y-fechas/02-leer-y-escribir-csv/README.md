# Leer y escribir CSV

`leer_csv.ipynb`: abre `datos/exportacion_pedidos.csv` con `with`, lo lee con
`csv.DictReader` y su separador `;`, quita la marca invisible con `utf-8-sig`,
convierte los importes que llegan como texto y escribe `importes.csv`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout leer_csv.ipynb > /dev/null
```

El `importes.csv` que sale se crea en esta carpeta y no se sube al repositorio.