# HAKU para Android Auto — prototipo 0.1.0

Este módulo es una prueba inicial de integración legítima con Android Auto para la Chevrolet Spin 2024 y un teléfono Samsung.

## Estado actual

- La app Android HAKU y el servicio Android for Cars están creados.
- La pantalla de Android Auto es informativa: sirve para comprobar detección y conexión.
- El workflow de GitHub Actions compila una APK de depuración y la publica como artefacto cuando termina correctamente.
- **Todavía no se ha verificado una compilación ni una prueba física en la Spin.** No considerar la APK funcional hasta que el workflow finalice en verde y se pruebe estacionado.

## Qué hace esta versión

- Instala una aplicación Android llamada HAKU.
- Declara un servicio de Android for Cars en la categoría de navegación.
- Presenta una pantalla informativa para comprobar si Android Auto/MyLink detecta y abre el servicio.

## Qué todavía NO hace

- No dibuja mapas ni calcula rutas.
- No reproduce películas en la pantalla del vehículo.
- No convierte video en mapas ni suplanta otra aplicación.
- No altera firmware, cableado, señales de velocidad, freno o bloqueo de video.
- No está aprobada para Google Play ni se garantiza que MyLink la muestre.

Android Auto proyectado aplica restricciones por categoría y plantillas. Una app de navegación debe ofrecer navegación real; declarar esa categoría no habilita una superficie de video ni elimina las restricciones de reproducción.

## Compilar la APK desde GitHub

1. Abrir la pestaña **Actions** del repositorio.
2. Seleccionar **Build HAKU Android Auto prototype**.
3. Ejecutar **Run workflow** sobre la rama `main` si todavía no hay una ejecución automática.
4. Esperar a que el trabajo **build-debug-apk** termine correctamente.
5. En la ejecución, descargar el artefacto **HAKU-AndroidAuto-debug**.
6. Extraer el ZIP e instalar `app-debug.apk` en el Samsung. Android puede pedir autorización para instalar desde esa fuente.
7. Probar la conexión con el vehículo únicamente estacionado.

Workflow: https://github.com/pitucorporacion-collab/HAKU/actions/workflows/android-auto-prototype.yml

## Abrir y compilar localmente

1. Abrir la carpeta `android/` con Android Studio.
2. Esperar la sincronización de Gradle.
3. Compilar el módulo `app`.
4. Instalar el APK en un teléfono Android compatible.
5. Probar primero en Android Auto Desktop Head Unit (DHU) o en un entorno estacionario.

Requisitos: JDK 17, Gradle 8.13 y Android SDK 36.

## Seguridad antes de distribuir

El prototipo usa `HostValidator.ALLOW_ALL_HOSTS_VALIDATOR` solo para pruebas locales. Antes de cualquier distribución debe reemplazarse por validación de hosts permitidos. La app también requiere completar la implementación y revisión de calidad de Android for Cars.

## Documentación oficial

- https://developer.android.com/training/cars/apps/library
- https://developer.android.com/training/cars/apps/navigation
- https://developer.android.com/training/cars/apps/library/set-up-project
