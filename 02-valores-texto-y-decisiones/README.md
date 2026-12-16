# Módulo 2. Valores, texto y decisiones

Importes que cuadran, textos limpios, condiciones y mensajes de error que se
entienden.

| Lección | Carpeta |
|---|---|
| Variables y números | [`01-variables-y-numeros`](01-variables-y-numeros/) |
| Texto: limpiar y dar formato | [`02-texto-limpiar-y-formatear`](02-texto-limpiar-y-formatear/) |
| Decidir con if, elif y else | [`03-condiciones-if`](03-condiciones-if/) |
| Leer un mensaje de error | [`04-leer-errores`](04-leer-errores/) |

Ninguna lección de este módulo usa los datos de Brújula: los valores y los textos
se escriben a mano, tal como llegan de un fichero. Aun así, descarga los datos
para poder ejecutar el resto del repositorio:

```bash
uv run python datos/descargar.py
```

Los cuatro cuadernos se ejecutan de principio a fin. En `04-leer-errores` los
errores se capturan con `try` y `except` para que el cuaderno no se pare.

Además de las lecciones, esta carpeta tiene dos extras:

- [`chuleta.md`](chuleta.md): los métodos de texto, los formatos de la f-string y
  las condiciones, en tabla.
- [`practicas/`](practicas/): dos prácticas nuevas para rellenar, con su solución
  en `practicas/soluciones/`. El detalle está en
  [`practicas/README.md`](practicas/README.md).