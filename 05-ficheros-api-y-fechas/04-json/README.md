# JSON: datos dentro de datos

`json.ipynb`: monta ocho pedidos con sus líneas y su opinión, los guarda en
`pedidos_web.json`, los vuelve a leer, trata los campos que a veces faltan con
`get()` y aplana el pedido en filas.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout json.ipynb > /dev/null
```

El `pedidos_web.json` se crea en esta carpeta y no se sube al repositorio.