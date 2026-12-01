package ar.com.haku.androidauto

import androidx.car.app.CarContext
import androidx.car.app.Screen
import androidx.car.app.model.Action
import androidx.car.app.model.MessageTemplate
import androidx.car.app.model.Template

/**
 * Pantalla informativa de conexión. No pretende ser un mapa ni una
 * interfaz de reproducción multimedia.
 */
class HakuConnectionScreen(carContext: CarContext) : Screen(carContext) {
    override fun onGetTemplate(): Template =
        MessageTemplate.Builder("HAKU se conectó a Android Auto.")
            .setTitle("HAKU · Prueba de conexión")
            .setHeaderAction(Action.APP_ICON)
            .build()
}
