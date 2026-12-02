# VISION LINK

Aplicación Windows de dos equipos para captura visual y análisis asistido.

## Arquitectura

- **PC 1 / Emisor:** detecta el gesto de mouse, captura el monitor principal y envía JPEG por la LAN.
- **PC 2 / Receptor:** recibe la imagen en un endpoint autenticado y la guarda en `data/inbox/`.
- **Siguiente etapa:** análisis de preguntas con Gemini en PC 2; después, integración controlada con una aplicación autorizada.

> Esta primera versión implementa y prueba la transmisión de imágenes. Todavía no hace clic ni ejecuta acciones basadas en respuestas de IA.

## Requisitos

Windows 10/11, Python 3.11 o superior y ambas PC en la misma red privada Wi-Fi/Ethernet.

## Instalar en PC 2 (receptor)

1. Clonar o descargar este repositorio.
2. En PowerShell, dentro de la carpeta:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```
3. Abrir `.env` y reemplazar `VISION_LINK_TOKEN` por una clave aleatoria larga (mínimo 32 caracteres).
4. Iniciar: `python -m receiver.main`
5. Ejecutar `ipconfig` y anotar la IPv4 del adaptador Wi-Fi/Ethernet activo.
6. Permitir Python o TCP 8765 en el Firewall de Windows **solo para redes privadas**.

Comprobar desde PC 2: abrir `http://127.0.0.1:8765/health`.

## Instalar en PC 1 (emisor)

1. Descargar/clonar el repositorio y crear el entorno virtual como arriba.
2. Instalar dependencias: `pip install -r requirements.txt`.
3. Copiar `config/emitter.example.json` como `config/emitter.json`.
4. Editar `config/emitter.json`: poner la IP LAN de PC 2 en `receiver_url`.
5. Crear un `.env` local con el mismo `VISION_LINK_TOKEN` configurado en PC 2.
6. Iniciar: `python -m emitter.main`.

## Gesto de captura

Mantener presionado el botón izquierdo y, sin soltarlo, presionar el botón central (ruedita). El programa captura el monitor principal y lo transmite.

Prueba manual opcional desde PC 1: `python -m emitter.send_test`.

## Seguridad y privacidad

- Usar únicamente en una red privada de confianza.
- No abrir ni redirigir el puerto 8765 desde Internet.
- El token protege el endpoint, pero HTTP no cifra el contenido. Para redes no confiables debe añadirse TLS/VPN.
- Evitar capturar contraseñas, conversaciones privadas, datos financieros o información sensible.
- La IA no debe ejecutar código arbitrario ni decidir acciones fuera de una lista explícita y validada.
