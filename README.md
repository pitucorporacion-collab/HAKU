# VISION LINK - Portable para Windows

Dos programas independientes compilados como EXE. El usuario final no necesita instalar Python.

## Obtener los programas

Abre GitHub Actions, entra en el workflow Build VISION LINK portable apps, abre la última ejecución exitosa y descarga el artifact VISION-LINK-Portable-Windows. Dentro están los ZIP separados para Receptor y Emisor.

## PC 2 - Receptor

1. Extrae VISION-LINK-Receptor-Portable.zip.
2. Edita config/receiver.json y cambia token por una clave privada de al menos 32 caracteres.
3. Ejecuta VISION-LINK-Receptor.exe y permite el acceso en Firewall solo para redes privadas.
4. Las capturas se guardan en data/inbox, junto al programa.

## PC 1 - Emisor

1. Extrae VISION-LINK-Emisor-Portable.zip.
2. Edita config/emitter.json: coloca la IPv4 de PC 2 en receiver_url y pega exactamente el mismo token.
3. Ejecuta VISION-LINK-Emisor.exe.
4. Mantén clic izquierdo y pulsa la rueda central para capturar y enviar.

Ambas PC deben estar en la misma red privada. No expongas el puerto 8765 a Internet. HTTP no cifra las imágenes. Esta versión transmite y guarda capturas; Gemini y automatización se incorporarán después.
