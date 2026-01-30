"""
Funciones auxiliares y lógica del navegador para el bot de difusión WhatsApp.
"""

import os
import re
import random
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

import config


def iniciar_navegador():
    """
    Configura y abre Chrome con perfil persistente para mantener sesión de WhatsApp.
    """
    os.makedirs(config.CHROME_PROFILE_DIR, exist_ok=True)

    options = Options()
    options.add_argument(f"--user-data-dir={config.CHROME_PROFILE_DIR}")
    options.add_argument("--profile-directory=Default")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    return driver


def formatear_numero(numero_raw, codigo_pais=None):
    """
    Limpia el número y añade código de país si no lo tiene.
    Elimina espacios, guiones y paréntesis. Solo deja dígitos.
    """
    if codigo_pais is None:
        codigo_pais = config.CODIGO_PAIS_DEFAULT

    numero = re.sub(r"\D", "", str(numero_raw).strip())

    if not numero:
        return None

    # Si ya tiene muchos dígitos, asumir que incluye código de país
    if len(numero) >= 12:
        return numero

    # Si empieza con 0, quitarlo (indicador local)
    if numero.startswith("0"):
        numero = numero[1:]

    # Añadir código de país si no está
    if not numero.startswith(codigo_pais):
        numero = codigo_pais + numero

    return numero


def escribir_log(mensaje, exito=True):
    """Registra una línea en envio.log con fecha y estado."""
    os.makedirs(config.LOGS_DIR, exist_ok=True)
    estado = "EXITO" if exito else "ERROR"
    linea = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] [{estado}] {mensaje}\n"
    with open(config.ENVIO_LOG, "a", encoding="utf-8") as f:
        f.write(linea)


def pausa_anti_bloqueo():
    """Espera aleatoria entre PAUSA_MIN_SEG y PAUSA_MAX_SEG (segundos)."""
    segundos = random.randint(config.PAUSA_MIN_SEG, config.PAUSA_MAX_SEG)
    import time
    time.sleep(segundos)


def enviar_mensaje_whatsapp(driver, numero, mensaje_texto):
    """
    Navega a la URL de envío, espera la caja de chat y simula ENTER para enviar.
    Retorna True si se envió correctamente, False en caso contrario.
    """
    from urllib.parse import quote

    texto_codificado = quote(mensaje_texto)
    url = f"https://web.whatsapp.com/send?phone={numero}&text={texto_codificado}"
    driver.get(url)

    try:
        # Esperar a que aparezca la caja de texto o el panel de chat (máx TIMEOUT_CARGA_CHAT)
        # WhatsApp Web: el selector del cuadro de mensaje puede variar; usamos uno genérico
        wait = WebDriverWait(driver, config.TIMEOUT_CARGA_CHAT)
        # Selector para el div/contenteditable donde se escribe el mensaje
        caja = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div[contenteditable='true'][data-tab='10']")
            )
        )
        # Pequeña espera para que cargue el contenido
        import time
        time.sleep(2)
        # Simular ENTER para enviar (el mensaje ya viene en la URL)
        caja.send_keys(Keys.ENTER)
        time.sleep(1)
        return True
    except Exception:
        return False
