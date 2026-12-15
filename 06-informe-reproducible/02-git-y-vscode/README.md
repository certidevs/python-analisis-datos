# Guardar versiones con Git en VS Code

Esta lección no tiene cuaderno. Aquí está el fichero sobre el que se practica:

- `informe.py`: el informe de la semana, que suma la columna `importe` de
  `datos/ventas_semana.csv`. Se cambia, se mira la diferencia, se descarta el
  cambio y se confirma una versión con un mensaje que se entiende.

```bash
uv run python informe.py
```

Las órdenes de Git que se usan en la lección:

```bash
# Presentarte a Git, una sola vez por ordenador
git config --global user.name "Tu nombre"
git config --global user.email "tu@correo.com"

# Comprobar que está instalado y con qué nombre firma
git --version
git config user.name

# El repositorio de la lección se crea desde el panel de control de código de
# VS Code, con Initialize Repository, que equivale a esto:
git init
```

Y el `.gitignore` de esa carpeta, con lo que Git no debe guardar:

```text
.venv/
.env
datos/ventas.csv
```

Este repositorio ya trae su propio `.gitignore`, en la carpeta de arriba.