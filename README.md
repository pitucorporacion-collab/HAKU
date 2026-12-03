# VISION LINK / HAKU

Aplicación Windows de dos equipos para captura visual y análisis asistido.

## Arquitectura

- **PC 1 / Emisor:** detecta el gesto de mouse, captura el monitor principal y envía JPEG por la LAN.
- **PC 2 / Receptor:** recibe la imagen en un endpoint autenticado y la guarda en `data/inbox/`.
- **HAKU-Agent:** en la PC receptora, envía cada captura nueva a Gemini API y guarda la respuesta en `data/results/`.

## Configuración Gemini

Editar `config/gemini.json` en la PC receptora:
- `api_key`: clave privada creada en Google AI Studio.
- `model`: modelo Gemini habilitado para el proyecto.
- `prompt`: instrucción para responder primero con A/B/C/D/E o VERDADERO/FALSO, luego punto y coma y explicación breve.

No subir la API key a GitHub ni compartirla. El archivo real `config/gemini.json` es local y debe mantenerse privado.

Cada imagen se procesa una vez. Si el receptor se reinicia, las capturas sin resultado se recuperan al iniciar. Las respuestas se guardan como archivos TXT con el mismo nombre base de la captura. Los errores se guardan en archivos `.error.txt`.

## Conexión con Galaxy Watch / Android

El receptor también expone un canal WebSocket autenticado para aplicaciones Watch y Android:

- Capturas del emisor: `http://IP-DE-LA-PC:9000/capture` (el emisor configura la base `http://IP-DE-LA-PC:9000`; el cliente agrega `/capture`).
- URL del reloj/Android: `ws://IP-DE-LA-PC:9000/watch`.
- Ambos servicios (HTTP para capturas y WebSocket para Watch/Android) comparten el puerto `9000` del mismo receptor.
- Autenticación: encabezado `Authorization: Bearer TOKEN`, usando el mismo token privado de `config/receiver.json`.
- Al conectarse, el dispositivo recibe la última respuesta guardada; las respuestas nuevas se transmiten en tiempo real.
- El último mensaje queda guardado en `data/watch/latest.json` para permitir recuperar la conexión.
- El reloj/teléfono y la PC deben estar en la misma red local y el firewall debe permitir TCP 9000.
- No abrir ni redirigir este puerto a Internet.

Formato JSON enviado: `type`, `id`, `filename`, `answer` y `created_at`.

## Requisitos

Windows 10/11, Python 3.11 o superior y ambas PC en la misma red privada Wi-Fi/Ethernet.

## Instalar en PC receptora

1. Extraer el ZIP completo.
2. Configurar `config/receiver.json` con un token privado de al menos 32 caracteres, host `0.0.0.0` y puerto `9000`.
3. Configurar `config/gemini.json` con tu API key privada.
4. Ejecutar `VISION-LINK-Receptor.exe` y dejarlo abierto/minimizado.
5. Capturas: `data/inbox/`. Respuestas: `data/results/`.

## Instalar en PC emisora

1. Extraer el ZIP completo.
2. En `config/emitter.json`, configurar la URL del receptor y el mismo token privado.
3. Ejecutar `Wallspixel.exe`.

## Gesto de captura

Mantener presionado el botón izquierdo y, sin soltarlo, presionar el botón central (ruedita).

## Seguridad y privacidad

- Usar únicamente en una red privada de confianza.
- No abrir ni redirigir el puerto 9000 desde Internet.
- La API key se almacena localmente en la PC receptora y no debe incluirse en el repositorio.
- Evitar capturar contraseñas, conversaciones privadas, datos financieros o información sensible.
- La IA no ejecuta acciones en la computadora; solamente analiza la imagen y guarda texto.
