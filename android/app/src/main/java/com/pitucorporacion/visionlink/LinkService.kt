package com.pitucorporacion.visionlink

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.content.Intent
import android.os.Build
import android.os.IBinder
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import androidx.core.app.NotificationCompat
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.Response
import okhttp3.WebSocket
import okhttp3.WebSocketListener
import org.json.JSONObject
import java.util.concurrent.TimeUnit

class LinkService : Service() {
    companion object {
        const val EXTRA_URL = "url"
        const val EXTRA_TOKEN = "token"
        private const val CHANNEL_ID = "vision_link_connection"
        private const val NOTIFICATION_ID = 4102
    }

    private val prefs by lazy { getSharedPreferences("vision_link", MODE_PRIVATE) }
    private val client by lazy {
        OkHttpClient.Builder()
            .readTimeout(0, TimeUnit.MILLISECONDS)
            .pingInterval(20, TimeUnit.SECONDS)
            .build()
    }
    private var socket: WebSocket? = null
    private var currentUrl = ""
    private var currentToken = ""
    private val handler by lazy { android.os.Handler(mainLooper) }
    private var reconnectTask: Runnable? = null

    override fun onCreate() {
        super.onCreate()
        createNotificationChannel()
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        currentUrl = intent?.getStringExtra(EXTRA_URL) ?: prefs.getString("url", "").orEmpty()
        currentToken = intent?.getStringExtra(EXTRA_TOKEN) ?: prefs.getString("token", "").orEmpty()
        if (currentUrl.isBlank() || currentToken.length < 32) {
            stopSelf()
            return START_NOT_STICKY
        }
        startForeground(NOTIFICATION_ID, buildNotification("Conectando al receptor…"))
        connectSocket()
        return START_STICKY
    }

    private fun connectSocket() {
        socket?.cancel()
        val request = Request.Builder()
            .url(currentUrl)
            .header("Authorization", "Bearer $currentToken")
            .build()
        socket = client.newWebSocket(request, object : WebSocketListener() {
            override fun onOpen(webSocket: WebSocket, response: Response) {
                saveStatus("Conectado")
                updateNotification("Conectado al receptor")
            }

            override fun onMessage(webSocket: WebSocket, text: String) {
                try {
                    val payload = JSONObject(text)
                    if (payload.optString("type") != "answer") return
                    val id = payload.optString("id")
                    if (id.isBlank() || id == prefs.getString("last_id", "")) return
                    val answer = payload.optString("answer")
                    prefs.edit()
                        .putString("last_id", id)
                        .putString("last_answer", answer)
                        .apply()
                    vibrateFor(answer)
                    saveStatus("Conectado · respuesta recibida")
                } catch (_: Exception) {
                    saveStatus("Mensaje recibido con formato inválido")
                }
            }

            override fun onClosing(webSocket: WebSocket, code: Int, reason: String) {
                webSocket.close(code, reason)
            }

            override fun onClosed(webSocket: WebSocket, code: Int, reason: String) {
                scheduleReconnect()
            }

            override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) {
                saveStatus("Sin conexión · reintentando")
                updateNotification("Sin conexión · reintentando")
                scheduleReconnect()
            }
        })
    }

    private fun scheduleReconnect() {
        if (reconnectTask != null) return
        reconnectTask = Runnable {
            reconnectTask = null
            if (currentUrl.isNotBlank()) connectSocket()
        }
        handler.postDelayed(reconnectTask!!, 5000)
    }

    private fun vibrateFor(rawAnswer: String) {
        val option = rawAnswer.substringBefore(";").trim().uppercase()
        val pattern = when (option) {
            "A" -> longArrayOf(0, 130)
            "B" -> longArrayOf(0, 130, 160, 130)
            "C" -> longArrayOf(0, 130, 160, 130, 160, 130)
            "D" -> longArrayOf(0, 130, 160, 130, 160, 130, 160, 130)
            "E" -> longArrayOf(0, 130, 160, 130, 160, 130, 160, 130, 160, 130)
            "VERDADERO" -> longArrayOf(0, 350)
            "FALSO" -> longArrayOf(0, 100, 140, 100)
            else -> return
        }
        try {
            val vibrator = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                (getSystemService(VIBRATOR_MANAGER_SERVICE) as VibratorManager).defaultVibrator
            } else {
                @Suppress("DEPRECATION")
                getSystemService(VIBRATOR_SERVICE) as Vibrator
            }
            if (vibrator.hasVibrator()) {
                vibrator.vibrate(VibrationEffect.createWaveform(pattern, -1))
            }
        } catch (_: Exception) {
            // Some Wear OS devices may restrict haptics while in power-saving modes.
        }
    }

    private fun saveStatus(value: String) {
        prefs.edit().putString("status", value).apply()
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                "Conexión VISION LINK",
                NotificationManager.IMPORTANCE_LOW
            )
            getSystemService(NotificationManager::class.java).createNotificationChannel(channel)
        }
    }

    private fun buildNotification(text: String): Notification =
        NotificationCompat.Builder(this, CHANNEL_ID)
            .setSmallIcon(android.R.drawable.stat_notify_sync)
            .setContentTitle("VISION LINK")
            .setContentText(text)
            .setOngoing(true)
            .build()

    private fun updateNotification(text: String) {
        getSystemService(NotificationManager::class.java)
            .notify(NOTIFICATION_ID, buildNotification(text))
    }

    override fun onDestroy() {
        reconnectTask?.let(handler::removeCallbacks)
        reconnectTask = null
        socket?.close(1000, "Service stopped")
        client.dispatcher.executorService.shutdown()
        saveStatus("Desconectado")
        super.onDestroy()
    }

    override fun onBind(intent: Intent?): IBinder? = null
}
