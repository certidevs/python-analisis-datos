# Módulo 1. Tu primer análisis

Un análisis completo en pequeño, la instalación del entorno y tu primer cuaderno
que responde a una pregunta de negocio con las ventas de una semana.

| Lección | Carpeta |
|---|---|
| El trabajo de un analista de datos | [`01-el-trabajo-del-analista`](01-el-trabajo-del-analista/) |
| Instalar VS Code, uv y Python | [`02-instalar-herramientas`](02-instalar-herramientas/) |
| Cuadernos de Jupyter paso a paso | [`03-cuadernos-jupyter`](03-cuadernos-jupyter/) |
| Del CSV a la respuesta | [`04-del-csv-a-la-respuesta`](04-del-csv-a-la-respuesta/) |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos de este módulo se leen y se ejecutan de arriba abajo. La
explicación de cada paso está en la lección del curso.

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): las órdenes de pandas del módulo, en tabla.
- [`practicas/`](practicas/): dos análisis nuevos para rellenar, con su solución
  en `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).