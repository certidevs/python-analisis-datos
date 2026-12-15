# Tu propio módulo de indicadores

Dos ficheros:

- `indicadores.py`: las funciones de la lección en un módulo del proyecto, con su
  bloque `if __name__ == "__main__":`.
- `modulo.ipynb`: el cuaderno que las importa, con `import`, `from ... import`,
  `autoreload` y `statistics`.

```bash
uv run python indicadores.py
uv run jupyter nbconvert --to notebook --execute --stdout modulo.ipynb > /dev/null
```

El cuaderno importa `indicadores`, así que los dos ficheros tienen que estar en la
misma carpeta.