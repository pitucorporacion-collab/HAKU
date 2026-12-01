package ar.com.haku.androidauto

import androidx.car.app.CarAppService
import androidx.car.app.Session
import androidx.car.app.validation.HostValidator

/**
 * Prototipo de integración legítima con Android Auto.
 *
 * ALLOW_ALL_HOSTS_VALIDATOR se usa únicamente para pruebas locales.
 * Antes de distribuir la aplicación debe reemplazarse por validación
 * de hosts permitidos y completarse la revisión de calidad de Google.
 */
class HakuCarAppService : CarAppService() {
    override fun createHostValidator(): HostValidator =
        HostValidator.ALLOW_ALL_HOSTS_VALIDATOR

    override fun onCreateSession(): Session = HakuSession()
}
