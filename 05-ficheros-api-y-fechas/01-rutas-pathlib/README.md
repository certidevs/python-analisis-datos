# Rutas de ficheros con pathlib

`rutas.ipynb`: carpeta de trabajo, unir rutas con `/`, `name`, `stem` y `suffix`,
listar los datos con su tamaño, el `FileNotFoundError` de una ruta que no lleva a
nada y `mkdir(exist_ok=True)`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout rutas.ipynb > /dev/null
```

Al ejecutarlo se crea la carpeta `informes` aquí al lado, para ver que `mkdir` no
falla la segunda vez.