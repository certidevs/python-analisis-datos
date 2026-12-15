# Datos que fallan: try y except

`excepciones.ipynb`: una fila con `sin precio` que no para el cálculo, `except
ValueError` frente a `except:` a secas, el recuento de las filas apartadas y
`raise` para el dato imposible.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout excepciones.ipynb > /dev/null
```

Los errores se capturan para que el cuaderno llegue al final. Los avisos de
`print` forman parte del resultado, no son un fallo.