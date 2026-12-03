package com.pitucorporacion.visionlink

import android.Manifest
import android.app.Activity
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.view.Gravity
import android.view.ViewGroup
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import androidx.core.content.ContextCompat

class MainActivity : Activity() {
    private val prefs by lazy { getSharedPreferences("vision_link", MODE_PRIVATE) }
    private lateinit var urlInput: EditText
    private lateinit var tokenInput: EditText
    private lateinit var status: TextView
    private lateinit var lastAnswer: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        buildScreen()
        requestNotificationPermissionIfNeeded()
    }

    private fun buildScreen() {
        val density = resources.displayMetrics.density
        fun dp(value: Int) = (value * density).toInt()
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER_HORIZONTAL
            setPadding(dp(18), dp(18), dp(18), dp(18))
        }
        val scroll = ScrollView(this).apply { addView(root) }
        setContentView(scroll)

        root.addView(TextView(this).apply {
            text = "VISION LINK"
            textSize = 22f
            gravity = Gravity.CENTER
        }, matchWidth())

        status = TextView(this).apply {
            text = "Desconectado"
            textSize = 14f
            gravity = Gravity.CENTER
            setPadding(0, dp(10), 0, dp(12))
        }
        root.addView(status, matchWidth())

        urlInput = EditText(this).apply {
            hint = "ws://IP-DE-LA-PC:9000/watch"
            setSingleLine(true)
            setText(prefs.getString("url", ""))
        }
        root.addView(urlInput, matchWidth())

        tokenInput = EditText(this).apply {
            hint = "Token privado del receptor"
            setSingleLine(true)
            inputType = 0x00000081
            setText(prefs.getString("token", ""))
        }
        root.addView(tokenInput, matchWidth())

        root.addView(Button(this).apply {
            text = "CONECTAR"
            setOnClickListener { connect() }
        }, matchWidth())

        root.addView(Button(this).apply {
            text = "DETENER CONEXIÓN"
            setOnClickListener {
                stopService(Intent(this@MainActivity, LinkService::class.java))
                status.text = "Conexión detenida"
            }
        }, matchWidth())

        lastAnswer = TextView(this).apply {
            textSize = 18f
            gravity = Gravity.CENTER
            setPadding(0, dp(18), 0, dp(8))
            text = prefs.getString("last_answer", "Esperando respuesta…")
        }
        root.addView(lastAnswer, matchWidth())

        root.addView(TextView(this).apply {
            text = "Dejá esta conexión activa para recibir las respuestas de Gemini y ejecutar la vibración."
            textSize = 12f
            gravity = Gravity.CENTER
        }, matchWidth())
    }

    private fun matchWidth() = LinearLayout.LayoutParams(
        ViewGroup.LayoutParams.MATCH_PARENT,
        ViewGroup.LayoutParams.WRAP_CONTENT
    ).apply { bottomMargin = (8 * resources.displayMetrics.density).toInt() }

    private fun connect() {
        val url = urlInput.text.toString().trim()
        val token = tokenInput.text.toString().trim()
        if (!url.startsWith("ws://") && !url.startsWith("wss://")) {
            status.text = "Ingresá una dirección ws:// válida"
            return
        }
        if (token.length < 32) {
            status.text = "El token debe tener al menos 32 caracteres"
            return
        }
        prefs.edit().putString("url", url).putString("token", token).apply()
        val intent = Intent(this, LinkService::class.java)
            .putExtra(LinkService.EXTRA_URL, url)
            .putExtra(LinkService.EXTRA_TOKEN, token)
        ContextCompat.startForegroundService(this, intent)
        status.text = "Conectando…"
    }

    private fun requestNotificationPermissionIfNeeded() {
        if (Build.VERSION.SDK_INT >= 33 &&
            checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED
        ) {
            requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), 501)
        }
    }

    override fun onResume() {
        super.onResume()
        if (::lastAnswer.isInitialized) {
            lastAnswer.text = prefs.getString("last_answer", "Esperando respuesta…")
            status.text = prefs.getString("status", "Desconectado")
        }
    }
}
