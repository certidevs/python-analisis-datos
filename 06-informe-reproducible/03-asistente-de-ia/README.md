# Pedir código a una IA y comprobarlo

`asistente_ia.ipynb`: una petición con datos, objetivo, reglas y un ejemplo; la
respuesta que parece buena y falla sin avisar; el caso hecho a mano, el total
conocido y el caso límite; y las cuatro pruebas que se quedan.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout asistente_ia.ipynb > /dev/null
```

Las dos peticiones que se pegan al asistente están en celdas de texto, para que
queden a la vista. No pegues nombres, correos ni claves: un asistente puede leer
el fichero abierto y enviarlo a un servicio externo.