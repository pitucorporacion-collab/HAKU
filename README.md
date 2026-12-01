# HAKU

HAKU es un proyecto de reproductor multimedia pensado para utilizarse en la pantalla original Chevrolet MyLink táctil de 7 pulgadas de una Chevrolet Spin 2024.

## Objetivo del proyecto

- Utilizar un pendrive como fuente de videos y música.
- No depender de un teléfono, Android Auto ni Apple CarPlay.
- Priorizar el uso de la pantalla original del vehículo.
- Mantener una interfaz sencilla, rápida y en español.
- Investigar primero qué integraciones admite la unidad MyLink concreta antes de elegir hardware o desarrollar una interfaz que no pueda ejecutarse en ella.

## Estado actual

**Fase 0 — compatibilidad de MyLink.**

El repositorio comienza con documentación y una investigación técnica. Todavía no hay una aplicación instalada en MyLink ni está demostrada la posibilidad de ejecutar una interfaz de terceros en esa unidad.

El puerto USB de MyLink está destinado a dispositivos y archivos multimedia compatibles; no debe suponerse que permite ejecutar programas externos. La reproducción de video también puede estar sujeta a restricciones de seguridad del vehículo.

## Decisiones técnicas pendientes

1. Identificar la versión exacta de la unidad MyLink (modelo, generación y versión de software).
2. Confirmar qué formatos de video y audio reproduce desde USB.
3. Determinar si existe una interfaz de video externa compatible con esa unidad.
4. Determinar si admite alguna plataforma de aplicaciones o proyección que permita una experiencia HAKU sin teléfono.
5. Elegir una arquitectura únicamente después de verificar la compatibilidad.

## Principio de seguridad

HAKU no modificará ni anulará los sistemas de seguridad del vehículo ni intentará habilitar video para el conductor durante la marcha. Las pruebas de reproducción se realizarán con el vehículo estacionado.

## Próximo hito

Crear una prueba de compatibilidad reproducible con archivos multimedia de prueba y documentar el comportamiento de MyLink. No se comprará hardware adicional hasta tener una ruta de conexión demostrada.
