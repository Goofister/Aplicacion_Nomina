from PyQt6.QtCore import QThread
from PyQt6.QtWidgets import (QApplication,QTableWidgetItem, 
                            QMessageBox)
import sqlite3
import requests
import time
from datetime import datetime
import random
import os
from dotenv import load_dotenv

load_dotenv()
class TelegramWorker(QThread):
    def __init__(self, parent=None, tasa_cambio=1.0):
        super().__init__(parent)
        self.tasa_cambio = tasa_cambio
        self.TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
        self.CHAT_ID = self._obtener_chat_id()
        
    def _obtener_chat_id(self):
        try:
            with sqlite3.connect('Nomina.db') as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT IDTelegram FROM CONFIG LIMIT 1")
                result = cursor.fetchone()
                if not result or not result[0]:
                    QMessageBox.warning(None, "Advertencia", "Falta ID para el bot de Telegram")
                    return None
                return result[0]
        except Exception as e:
            print(f"❌ Error al obtener CHAT_ID: {e}")
            return None

    def run(self):
        if not self.CHAT_ID or not self.TOKEN:
            print("❌ Configuración incompleta para Telegram")
            return

        try:
            fecha_solo = datetime.now().date()
            self._enviar_mensaje(f"**Comienzo de la nómina: {fecha_solo}**")
            
            with sqlite3.connect('Nomina.db') as conn:
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                
                cursor.execute("SELECT DISTINCT tienda FROM Empleados")
                tiendas = cursor.fetchall()
                
                for tienda in tiendas:
                    local = tienda['tienda']
                    self._enviar_mensaje(f"📢 **Nómina de la tienda: {local}**")
                    time.sleep(1)

                    cursor.execute("""
                        SELECT nombre, apellido, cedula, telefono,
                        ROUND((Monto - 
                              ((CASE WHEN Diasfaltantes > 0 THEN (Monto/15)*Diasfaltantes ELSE 0 END) +
                              (CASE WHEN Horasfaltantes > 0 THEN (Monto/120)*Horasfaltantes ELSE 0 END))) * ?, 2) AS monto_final,
                        banco 
                        FROM Empleados 
                        WHERE tienda = ?
                    """, (float(self.tasa_cambio), local))
                    
                    for empleado in cursor.fetchall():
                        mensaje = (
                            f"👤 **{empleado['nombre']} {empleado['apellido']}**\n"
                            f"📝 Cédula: {empleado['cedula']}\n"
                            f"📱 Teléfono: {empleado['telefono']}\n"
                            f"💰 Monto: {empleado['monto_final']}\n"
                            f"🏦 Banco: {empleado['banco']}"
                        )
                        self._enviar_mensaje(mensaje)
                        time.sleep(random.uniform(0.5, 1.2))
                
                self._enviar_mensaje(f"**Fin de la nómina: {fecha_solo}**")

        except Exception as e:
            print(f"❌ Error en el hilo de Telegram: {e}")
            self._enviar_mensaje(f"⚠️ Error al procesar nómina: {str(e)}")

    def _enviar_mensaje(self, texto):
        if not texto or not self.CHAT_ID or not self.TOKEN:
            return
            
        try:
            response = requests.post(
                f"https://api.telegram.org/bot{self.TOKEN}/sendMessage",
                json={
                    "chat_id": self.CHAT_ID,
                    "text": texto,
                    "parse_mode": "Markdown",
                    "disable_notification": False
                },
                timeout=10
            )
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"❌ Error al enviar mensaje a Telegram: {e}")