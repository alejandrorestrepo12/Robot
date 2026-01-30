"""
Configuración central del Sistema de Difusión vía WhatsApp Web.
Ajusta tiempos y rutas sin modificar la lógica del código.
"""

import os

# --- Rutas ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
CHROME_PROFILE_DIR = os.path.join(BASE_DIR, "chrome_profile")

CONTACTOS_CSV = os.path.join(DATA_DIR, "contactos.csv")
ENVIO_LOG = os.path.join(LOGS_DIR, "envio.log")

# --- Tiempos (segundos) ---
# Espera máxima para que cargue la caja de chat en WhatsApp Web
TIMEOUT_CARGA_CHAT = 30

# Pausa entre mensajes (anti-bloqueo): mínimo y máximo para variación "humana"
PAUSA_MIN_SEG = 15
PAUSA_MAX_SEG = 25

# URL base de WhatsApp Web
WHATSAPP_WEB_URL = "https://web.whatsapp.com"

# Código de país por defecto si el número no lo incluye (ej: 57 Colombia, 52 México)
CODIGO_PAIS_DEFAULT = "57"
