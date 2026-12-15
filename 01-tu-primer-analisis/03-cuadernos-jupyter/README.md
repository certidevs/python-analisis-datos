# Cuadernos de Jupyter paso a paso

`cuadernos.ipynb`: celdas de código y de texto, la memoria del kernel y la
prueba de *Restart* y *Run All*. La explicación paso a paso está en la lección
del curso.

Ejecuta el cuaderno completo con:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout cuadernos.ipynb > /dev/null
```

Para verlo celda a celda, ábrelo en VS Code y elige el entorno del proyecto.