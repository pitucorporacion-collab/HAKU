package ar.com.haku.androidauto

import android.app.Activity
import android.os.Bundle
import android.widget.TextView

class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val message = TextView(this).apply {
            text = "HAKU\n\nPrototipo Android Auto 0.1.0\n\nEsta app prueba la conexión con Android Auto. No reproduce video ni modifica funciones del vehículo."
            textSize = 18f
            setPadding(32, 48, 32, 48)
        }
        setContentView(message)
    }
}
