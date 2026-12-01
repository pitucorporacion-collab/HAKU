# HAKU

HAKU prepara un pendrive de películas y música para el reproductor USB nativo de la pantalla Chevrolet MyLink de 7 pulgadas de una Spin 2024.

## Objetivo
- Usar un pendrive, sin depender del teléfono ni de Android Auto/CarPlay.
- Aprovechar la pantalla original del vehículo.
- Mantener la interfaz y organización en español.

## Límite técnico
El USB de MyLink lee archivos multimedia; no ejecuta programas externos. Copiar HAKU al pendrive no instala una aplicación ni reemplaza el menú de MyLink. Una interfaz propia requiere demostrar una entrada de video o integración compatible con esta unidad. HAKU no modifica firmware, señales del vehículo ni sistemas de seguridad, y no anula el bloqueo de video durante la marcha. Las pruebas se realizan con el vehículo estacionado.

## Perfil de video
El manual de la unidad indica MP4/H.264 y restricciones inferiores a 1280x720 y menos de 30 FPS. La herramienta usa un perfil conservador: MP4, H.264, 960x540, 25 FPS y AAC. La reproducción final debe probarse físicamente.

## HAKU Media Prep
Crea en el pendrive: HAKU/VIDEOS, HAKU/MUSICA, HAKU/CONFIG e INFORME.txt. No formatea ni borra el pendrive y evita sobrescribir nombres repetidos.

### Requisitos
- Python 3.10+
- FFmpeg y FFprobe disponibles en PATH

### Uso en Windows
```powershell
python haku_prep.py --source "C:\\MisVideos" --usb "E:\\"
```

### Uso en Linux/macOS
```bash
python3 haku_prep.py --source "$HOME/Videos" --usb "/media/usuario/PENDRIVE"
```

## Próximos hitos
1. Probar un MP4 de referencia en MyLink, con el vehículo estacionado.
2. Identificar el modelo y versión exactos de la unidad.
3. Verificar si existe una interfaz de video externa compatible.
4. Solo si se demuestra una ruta de entrada, diseñar una interfaz HAKU personalizada.

No se comprará hardware hasta verificar la conexión con la pantalla original.


## Aplicación Android Auto (prototipo)

El proyecto inicial para Android está en [android/](android/). La versión 0.1.0 permite probar si Android Auto reconoce el servicio HAKU y muestra una pantalla informativa. Todavía no es un navegador funcional ni genera un APK verificado. No simula mapas, no reproduce video en Android Auto y no modifica bloqueos o señales del vehículo.

Consulta [android/README.md](android/README.md) para abrirlo en Android Studio y conocer los pasos de prueba.
