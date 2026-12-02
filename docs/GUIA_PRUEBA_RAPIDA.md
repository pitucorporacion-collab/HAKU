# VISION LINK - Prueba de los dos programas

Esta versión contiene dos programas independientes para Windows: Receptor (PC 2) y Emisor (PC 1). La primera ejecución instala automáticamente las dependencias de Python.

## 1. Preparar PC 2 (receptor)

1. Descarga el ZIP del repositorio y extrae la carpeta.
2. Instala Python 3.11 o superior. En el instalador marca **Add Python to PATH**.
3. Haz doble clic en `INICIAR_RECEPTOR.bat`.
4. La primera vez se abrirá `.env`. Cambia `VISION_LINK_TOKEN` por una clave propia larga (32 caracteres o más), guarda y cierra.
5. Deja abierta la ventana del receptor.
6. En otra ventana de PowerShell ejecuta `ipconfig` y anota la IPv4 del adaptador Wi-Fi/Ethernet que estás usando.
7. En el Firewall de Windows permite Python en redes privadas si aparece el aviso. No habilites redes públicas.

## 2. Preparar PC 1 (emisor)

1. Descarga y extrae el mismo ZIP en PC 1.
2. Instala Python 3.11 o superior.
3. Haz doble clic en `INICIAR_EMISOR.bat`.
4. En `config/emitter.json`, reemplaza la IP de ejemplo por la IPv4 real de PC 2. Conserva el puerto 8765.
5. En `.env`, coloca exactamente el mismo token que configuraste en PC 2.
6. Guarda ambos archivos y cierra el Bloc de notas. El emisor comenzará a escuchar el mouse.

## 3. Probar

Con las dos PC conectadas a la misma red privada, en PC 1 mantén presionado el botón izquierdo del mouse y pulsa la rueda central. PC 2 debe guardar un archivo JPEG en `data/inbox/`.

También puedes ejecutar `PRUEBA_DE_CONEXION.bat` en PC 1 para enviar una captura de prueba sin usar el atajo del mouse.

## Qué incluye y qué no

- Incluye captura del monitor principal, envío JPEG por LAN con token y guardado en PC 2.
- Para detener cualquiera de los programas, vuelve a su ventana y pulsa Ctrl+C.
- No incluye todavía análisis Gemini, clics automáticos, icono en bandeja ni ejecutables .exe. Esta etapa sirve para validar que ambas PC se conectan y transmiten capturas.
- El tráfico HTTP no cifra la imagen. Úsalo solo en una red privada de confianza y nunca abras el puerto 8765 a Internet.
