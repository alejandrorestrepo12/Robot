"""
Ejecutor principal del Sistema de Difusión vía WhatsApp Web.
Lee contactos.csv, itera sobre cada contacto y envía el mensaje usando Selenium.
"""

import os
import sys
import time

import pandas as pd

import config
from utils import (
    iniciar_navegador,
    formatear_numero,
    escribir_log,
    pausa_anti_bloqueo,
    enviar_mensaje_whatsapp,
)


def main():
    # Mensaje a difundir (puedes cambiarlo o pasarlo por argumento)
    if len(sys.argv) > 1:
        mensaje = " ".join(sys.argv[1:])
    else:
        mensaje = (
            "Hola, este es un mensaje informativo de prueba. "
            "Gracias por tu atención."
        )

    # Asegurar que existan carpetas
    os.makedirs(config.DATA_DIR, exist_ok=True)
    os.makedirs(config.LOGS_DIR, exist_ok=True)

    if not os.path.exists(config.CONTACTOS_CSV):
        print(f"Error: No existe {config.CONTACTOS_CSV}")
        print("Crea el archivo con columnas: nombre, numero")
        sys.exit(1)

    # Leer contactos
    df = pd.read_csv(config.CONTACTOS_CSV)
    if "nombre" not in df.columns or "numero" not in df.columns:
        print("Error: contactos.csv debe tener columnas 'nombre' y 'numero'")
        sys.exit(1)

    contactos = df[["nombre", "numero"]].to_dict("records")
    total = len(contactos)
    print(f"Cargados {total} contactos. Mensaje a enviar:\n{mensaje[:80]}...\n")

    # Iniciar navegador
    driver = iniciar_navegador()
    driver.get(config.WHATSAPP_WEB_URL)

    print("Escanea el código QR de WhatsApp Web si te lo pide.")
    print("Cuando la sesión esté lista, espera 10 segundos...")
    time.sleep(10)

    exitos = 0
    fallos = 0

    for i, row in enumerate(contactos, 1):
        nombre = str(row["nombre"]).strip()
        numero_raw = row["numero"]
        numero = formatear_numero(numero_raw)

        if not numero:
            escribir_log(f"Mensaje a {nombre}: número inválido", exito=False)
            fallos += 1
            continue

        print(f"[{i}/{total}] Enviando a {nombre} ({numero})...")

        try:
            ok = enviar_mensaje_whatsapp(driver, numero, mensaje)
            if ok:
                escribir_log(f"Mensaje a {nombre}.", exito=True)
                exitos += 1
            else:
                escribir_log(f"Mensaje a {nombre}: timeout o error de interfaz.", exito=False)
                fallos += 1
        except Exception as e:
            escribir_log(f"Mensaje a {nombre}: {e}", exito=False)
            fallos += 1

        # Pausa anti-bloqueo entre mensajes (excepto después del último)
        if i < total:
            seg = __import__("random").randint(config.PAUSA_MIN_SEG, config.PAUSA_MAX_SEG)
            print(f"  Pausa {seg}s antes del siguiente...")
            pausa_anti_bloqueo()

    print(f"\n--- Fin --- Éxitos: {exitos}, Fallos: {fallos}")
    print(f"Log guardado en {config.ENVIO_LOG}")
    input("Pulsa Enter para cerrar el navegador...")
    driver.quit()


if __name__ == "__main__":
    main()
