# Del CSV a la respuesta

`canales.ipynb`: tu primer análisis completo. Lee `datos/ventas_semana.csv`,
revisa la tabla, calcula pedidos, importes y gasto por pedido de cada canal,
dibuja el gráfico y guarda el resultado.

Al ejecutarlo se crean aquí dos ficheros: `canales_semana.csv` y
`gasto_por_pedido.png`. No están en el repositorio porque se generan solos.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout canales.ipynb > /dev/null
```