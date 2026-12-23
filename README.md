# Aromagicare

Sitio de velas de soja hechas a mano en Córdoba. HTML, CSS y JavaScript sin dependencias.

- `armar_html.py` genera `index.html`: ahí se editan velas, textos y boxes. Correr `python3 armar_html.py`.
- `sitio.js`: `TELEFONO` es el WhatsApp que recibe los pedidos (también está en el pie, en `armar_html.py`).
- Los boxes de fiestas se muestran del 15/11 al 1/1. Desde el 26/12 queda solo Año Nuevo.

Se publica en https://www.shinecba.com/aromagicare/ copiando los archivos a la carpeta `aromagicare` del repo Shine-Website.

- `panel.html`: pedidos, precios, stock y compras. Se conecta con `config.js` (solo la clave publicable). Sin conectar, abre en modo de prueba.
- `imprenta/`: tarjetas para imprimir, con sus PDF.
