# Texto: limpiar y dar formato

`textos.ipynb`: una ciudad con espacios de más, un precio escrito como
`18,90 euros`, `strip()`, `replace()`, `split()` y f-strings con ancho y
porcentajes.

Los textos se escriben a mano, tal como llegan del fichero. No usa los datos de
Brújula.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout textos.ipynb > /dev/null
```