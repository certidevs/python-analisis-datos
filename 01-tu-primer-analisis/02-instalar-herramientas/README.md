# Instalar VS Code, uv y Python

Esta lección no tiene código: prepara el ordenador. Estas son las órdenes que se
usan, en la terminal de VS Code.

En Windows:

```powershell
winget install --id=astral-sh.uv -e
```

En macOS o Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Dentro de la carpeta del proyecto, para crear el entorno y añadir las
bibliotecas:

```bash
uv sync
uv add pandas matplotlib ipykernel
```

En este repositorio las bibliotecas ya están declaradas en `pyproject.toml`, así
que basta con `uv sync`. Comprueba que el cuaderno usa el entorno del proyecto:
*Select Kernel* y elige el que marca VS Code como recomendado.