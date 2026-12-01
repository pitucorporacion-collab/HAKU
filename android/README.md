# HAKU para Android Auto — prototipo 0.1.0

Este módulo es una prueba inicial de integración legítima con Android Auto para la Chevrolet Spin 2024.

## Qué hace esta versión

- Instala una aplicación Android llamada HAKU.
- Declara un servicio de Android for Cars en la categoría de navegación.
- Presenta una pantalla informativa para comprobar si Android Auto/MyLink detecta y abre el servicio.

## Qué todavía NO hace

- No dibuja mapas ni calcula rutas.
- No reproduce películas.
- No convierte video en mapas ni suplanta otra aplicación.
- No altera firmware, cableado, señales de velocidad, freno o bloqueo de video.
- No es una versión aprobada para Google Play ni se garantiza que MyLink la muestre sin habilitar el modo de desarrollador de Android Auto.

La categoría de navegación se declara para desarrollar el prototipo de integración. Para convertirse en una aplicación de navegación publicable deberá implementar navegación real, cumplir las políticas de calidad de Google y superar sus pruebas.

## Abrir y compilar

1. Abrir la carpeta `android/` con Android Studio.
2. Esperar la sincronización de Gradle.
3. Compilar el módulo `app`.
4. Instalar el APK en un teléfono Android compatible.
5. Probar primero en Android Auto Desktop Head Unit (DHU) o en un entorno estacionario.

Requisitos orientativos: Android Studio reciente, JDK 17 y SDK Android 36.

## Seguridad antes de distribuir

El prototipo usa `HostValidator.ALLOW_ALL_HOSTS_VALIDATOR` solo para pruebas locales. Antes de cualquier distribución debe reemplazarse por validación de hosts permitidos. La app también requiere completar la implementación y revisión de calidad de Android for Cars.

## Documentación oficial

- https://developer.android.com/training/cars/apps/library
- https://developer.android.com/training/cars/apps/navigation
- https://developer.android.com/training/cars/apps/library/set-up-project
