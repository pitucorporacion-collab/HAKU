package ar.com.haku.androidauto

import androidx.car.app.Screen
import androidx.car.app.Session

class HakuSession : Session() {
    override fun onCreateScreen(intent: android.content.Intent): Screen =
        HakuConnectionScreen(carContext)
}
