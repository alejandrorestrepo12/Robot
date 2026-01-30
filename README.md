# Sistema de Difusión Automatizada vía WhatsApp Web (Selenium)

**Versión:** 1.0  
**Tecnología principal:** Python + Selenium WebDriver  
**Estado:** Pendiente de Aprobación  

Herramienta interna (“Bot”) que automatiza el envío de mensajes informativos a una base de contactos mediante la interfaz web de WhatsApp, sin usar APIs de pago.

---

## Tabla de contenidos

1. [Resumen ejecutivo](#1-resumen-ejecutivo)
2. [Objetivos del proyecto](#2-objetivos-del-proyecto)
3. [Requerimientos técnicos](#3-requerimientos-técnicos)
4. [Estructura del proyecto](#4-estructura-del-proyecto)
5. [Instalación](#5-instalación)
6. [Uso](#6-uso)
7. [Configuración](#7-configuración)
8. [Flujo del proceso](#8-flujo-del-proceso)
9. [Riesgos y limitaciones](#9-riesgos-y-limitaciones)
10. [Plan de implementación](#10-plan-de-implementación)

---

## 1. Resumen ejecutivo

El objetivo es desarrollar una herramienta de software interna capaz de **automatizar el envío de mensajes de texto informativos** a una base de contactos mediante **WhatsApp Web**. A diferencia de soluciones comerciales (APIs de pago), este sistema **simula la interacción humana** usando un navegador controlado por Selenium, lo que elimina costos recurrentes por mensaje enviado. El propósito final es apoyar la difusión de una causa benéfica/social de manera eficiente.

---

## 2. Objetivos del proyecto

| # | Objetivo | Descripción |
|---|----------|-------------|
| 1 | **Automatización** | Eliminar la necesidad de copiar, pegar y enviar mensajes manualmente uno por uno. |
| 2 | **Cero costo operativo** | Usar la infraestructura existente (PC e internet) sin contratar servicios de mensajería masiva (Twilio/Meta API). |
| 3 | **Auditoría** | Generar un registro (log) detallado de qué mensajes se entregaron correctamente y cuáles fallaron. |
| 4 | **Seguridad de la cuenta** | Implementar pausas “humanas” entre mensajes para reducir el riesgo de bloqueo del número por WhatsApp. |

---

## 3. Requerimientos técnicos

| Recurso | Especificación |
|---------|----------------|
| **Hardware** | PC o laptop dedicada durante el proceso de envío (no se puede usar para otras tareas mientras el robot trabaja). |
| **Sistema operativo** | Windows 10/11, macOS o Linux. |
| **Navegador** | Google Chrome (última versión estable). |
| **Lenguaje** | Python 3.9 o superior. |
| **Conectividad** | Internet estable (mínimo ~10 Mbps) y smartphone con WhatsApp activo y batería. |
| **Dependencias** | `selenium`, `pandas`, `webdriver-manager` (ver `requirements.txt`). |

---

## 4. Estructura del proyecto

```
proyecto-difusion/
├── config.py           # Configuración central (tiempos, rutas, código de país)
├── main.py             # Ejecutor principal (orquestador)
├── utils.py            # Funciones auxiliares y lógica del navegador
├── requirements.txt    # Dependencias Python
├── README.md           # Este documento
├── data/               # Datos de entrada
│   └── contactos.csv   # Base de contactos (nombre, numero)
├── logs/               # Auditoría
│   └── envio.log       # Historial de envíos (se crea al ejecutar)
└── chrome_profile/     # (Autogenerado) Sesión de WhatsApp para no escanear QR cada vez
```

### Descripción de módulos

| Archivo | Función | Responsabilidad |
|---------|---------|-----------------|
| **config.py** | Configuración | Tiempos de espera, rutas, código de país y URL de WhatsApp Web. Permite ajustar la velocidad del bot sin tocar la lógica. |
| **utils.py** | Motor lógico | `iniciar_navegador()` (Chrome con perfil persistente), `formatear_numero()`, `escribir_log()`, `enviar_mensaje_whatsapp()`, pausas anti-bloqueo. |
| **main.py** | Ejecución | Lee `contactos.csv`, itera por cada contacto, construye URL `wa.me`, controla el navegador, registra resultados en `envio.log`. |
| **data/contactos.csv** | Entrada | CSV con columnas `nombre` y `numero`. Fuente de datos para el robot. |
| **logs/envio.log** | Salida | Líneas con formato: `[FECHA] [EXITO/ERROR] Mensaje a [nombre].` |

---

## 5. Instalación

### 5.1 Requisitos previos

- **Python 3.9+** instalado ([python.org](https://www.python.org/downloads/)).
- **Google Chrome** instalado y actualizado.

### 5.2 Pasos

1. **Clonar o copiar** la carpeta `proyecto-difusion` en tu equipo.

2. **Abrir una terminal** en la carpeta del proyecto:
   ```bash
   cd proyecto-difusion
   ```

3. **(Recomendado) Crear un entorno virtual:**
   ```bash
   python3 -m venv venv
   ```
   - En **macOS/Linux:** `source venv/bin/activate`
   - En **Windows:** `venv\Scripts\activate`

4. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Verificar** que exista el archivo `data/contactos.csv` con las columnas `nombre` y `numero`. Si no existe, créalo (ver sección [Uso](#6-uso)).

---

## 6. Uso

### 6.1 Preparar contactos

El archivo `data/contactos.csv` debe tener **exactamente** dos columnas:

| nombre | numero |
|--------|--------|
| Juan Pérez | 3001234567 |
| María García | 3109876543 |

- **nombre:** Identificador del contacto (para el log).
- **numero:** Número de teléfono. Puede ir con o sin código de país; si falta, se usa el de `config.py` (`CODIGO_PAIS_DEFAULT`). Solo dígitos (espacios, guiones y paréntesis se eliminan).

Ejemplo con código de país incluido:

```csv
nombre,numero
Juan,573001234567
María,573109876543
```

### 6.2 Ejecutar el script

**Con mensaje por defecto (el que está en el código):**
```bash
python main.py
```

**Con mensaje personalizado por argumentos:**
```bash
python main.py "Hola, este es un mensaje informativo. Gracias."
```

**Con mensaje largo (se pasa todo como un solo argumento de texto):**
```bash
python main.py "Texto del mensaje que quieres enviar a todos los contactos."
```

### 6.3 Primera ejecución (sesión de WhatsApp)

1. Se abrirá **Chrome** y cargará **WhatsApp Web**.
2. Si es la primera vez, aparecerá el **código QR**. Escanéalo con tu WhatsApp (teléfono) desde: *Ajustes → Dispositivos vinculados → Vincular un dispositivo*.
3. La sesión se guarda en `chrome_profile/`. En ejecuciones siguientes **no tendrás que escanear el QR** si usas la misma carpeta del proyecto.
4. El script espera unos segundos y luego empieza a enviar mensajes a cada contacto del CSV, con pausas entre uno y otro.

### 6.4 Durante la ejecución

- **No uses el PC** para otras tareas que requieran el navegador o el teclado; el robot controla Chrome.
- Verás en consola el progreso: `[1/10] Enviando a Juan...`, etc.
- Cada envío (éxito o error) se registra en `logs/envio.log`.

### 6.5 Al terminar

- Se muestra un resumen: **Éxitos** y **Fallos**.
- Se indica la ruta de `envio.log`.
- El script pide **Enter** para cerrar el navegador; después puedes revisar `logs/envio.log`.

---

## 7. Configuración

Toda la configuración editable está en **`config.py`**:

| Variable | Descripción | Valor por defecto |
|----------|-------------|-------------------|
| `TIMEOUT_CARGA_CHAT` | Segundos máximos de espera para que cargue la caja de chat en WhatsApp Web. | `30` |
| `PAUSA_MIN_SEG` | Mínimo de segundos de pausa entre un mensaje y el siguiente (anti-bloqueo). | `15` |
| `PAUSA_MAX_SEG` | Máximo de segundos de esa pausa (se elige un valor al azar entre min y max). | `25` |
| `CODIGO_PAIS_DEFAULT` | Código de país que se añade al número si no lo lleva (ej. 57 Colombia, 52 México, 34 España). | `"57"` |
| `CONTACTOS_CSV` | Ruta del CSV de contactos. | `data/contactos.csv` |
| `ENVIO_LOG` | Ruta del archivo de log. | `logs/envio.log` |

Ajustar estos valores no requiere tocar `main.py` ni `utils.py`.

---

## 8. Flujo del proceso

El robot sigue esta lógica:

1. **Inicialización**
   - Carga de `config.py`.
   - Apertura de Chrome con perfil de usuario (para reutilizar sesión de WhatsApp).
   - Lectura de `data/contactos.csv`.

2. **Por cada contacto (ciclo de envío)**
   - **Paso A:** Validar número (añadir código de país si falta).
   - **Paso B:** Construir URL: `https://web.whatsapp.com/send?phone=NUMERO&text=MENSAJE`.
   - **Paso C:** Navegar a esa URL.
   - **Paso D:** Esperar a que la caja de texto del chat esté visible (máx. `TIMEOUT_CARGA_CHAT` segundos). Si no aparece, se registra error y se pasa al siguiente.
   - **Paso E:** Simular pulsación de **ENTER** para enviar.
   - **Paso F:** Registrar en `envio.log` (éxito o error).

3. **Anti-bloqueo**
   - Entre cada mensaje (entre Paso F y el siguiente Paso A), el sistema hace una pausa aleatoria de **PAUSA_MIN_SEG** a **PAUSA_MAX_SEG** segundos.

---

## 9. Riesgos y limitaciones

Es importante entender las limitaciones de usar Selenium en lugar de la API oficial de WhatsApp:

| Riesgo | Probabilidad | Mitigación |
|--------|--------------|------------|
| **Bloqueo del número** | Media | Pausas largas entre mensajes (15–25 s). Se recomienda no superar ~500 mensajes/día por número. |
| **Cambios en WhatsApp Web** | Media | Si WhatsApp cambia el diseño (HTML/CSS), el selector del cuadro de mensaje puede fallar. Se mitiga usando simulación de tecla ENTER en lugar de depender de nombres de clase. Si falla, habría que actualizar el selector en `utils.py`. |
| **Números inválidos / sin WhatsApp** | Alta | El script usa `try/except`: si un número no tiene WhatsApp o falla, se registra como ERROR en el log y continúa con el siguiente. |
| **Uso del PC** | N/A | El PC queda ocupado mientras corre el script; Selenium controla el navegador. |

Al aprobar el uso de este sistema, se acepta el uso de Selenium y se conocen los riesgos del envío masivo no oficial.

---

## 10. Plan de implementación

| Fase | Actividad |
|------|-----------|
| **Día 1 – Instalación** | Instalar Python y dependencias (`pip install -r requirements.txt`). Crear estructura de carpetas si no existe. |
| **Día 1 – Prueba piloto** | Crear `contactos.csv` con 3 números internos (del equipo). Ejecutar el script y comprobar que la sesión se guarda y que los mensajes llegan. |
| **Día 2 – Datos** | Preparar la base real de contactos y cargarla en `data/contactos.csv`. |
| **Producción** | Ejecutar por lotes (ej. 100 contactos por ejecución). Revisar `logs/envio.log` después de cada lote. |

---

## Resumen rápido de comandos

```bash
# Entrar al proyecto
cd proyecto-difusion

# (Opcional) Entorno virtual
python3 -m venv venv && source venv/bin/activate   # macOS/Linux
# o: venv\Scripts\activate                         # Windows

# Instalar
pip install -r requirements.txt

# Ejecutar con mensaje por defecto
python main.py

# Ejecutar con tu mensaje
python main.py "Tu mensaje aquí"
```

---

## Soporte y mantenimiento

- **Logs:** Revisar `logs/envio.log` para ver qué contactos recibieron el mensaje y cuáles fallaron.
- **Selector de WhatsApp:** Si WhatsApp Web cambia su interfaz y el envío deja de funcionar, habrá que actualizar el selector del cuadro de mensaje en `utils.py` (función `enviar_mensaje_whatsapp`).
- **Código de país:** Ajustar `CODIGO_PAIS_DEFAULT` en `config.py` según el país de los números en `contactos.csv`.
