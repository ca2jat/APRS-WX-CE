# APRS-WX-CE 🌤️

**Estación Meteorológica APRS para Chile**

[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Versión](https://img.shields.io/badge/versión-1.4-blue.svg)

---

> Inspirado en [Python APRS WX](https://gitlab.com/hp3icc/python-aprs-wx) de **HP3ICC** 🇵🇦  
> Desarrollado por **CA2JAT** — Valle de Elqui, Chile 🇨🇱

> 🪟 [Guía de instalación para Windows disponible aquí](README.windows.md)

---

## Características

- 📡 Envía datos meteorológicos reales a la red APRS cada 30 minutos
- 🌡️ Fuente principal de datos: **Estaciones EMA de la DMC** (Dirección Meteorológica de Chile)
- 🔄 Respaldo automático con **OpenWeatherMap** si la DMC no está disponible
- 🚨 Alertas automáticas por calor extremo, helada, viento fuerte y lluvia intensa, enviadas como **boletín `BLN9WX`** que se ve en los equipos de radio
- 📋 Boletines diarios (BLN) con horario único por indicativo para evitar congestión en la red
- 🔥 Nivel de riesgo de incendio desde la DMC: BAJO / MEDIO / ALTO / EXTREMO
- 💾 Estado persistente: sobrevive a reinicios del servicio
- 🔁 Reintento automático en transmisiones fallidas

---

## Requisitos

- Python 3.x
- Raspberry Pi / Orange Pi / cualquier SBC con Linux (o Windows)
- Conexión a internet
- Indicativo de radioaficionado

```bash
sudo apt-get install python3-requests python3-pytz
```

---

## Fuentes de Datos

### DMC — Fuente Principal
Regístrate en [climatologia.meteochile.gob.cl](https://climatologia.meteochile.gob.cl) para obtener tu token API gratuito.

> ⚠️ Después de generar o cambiar el token en el sitio de la DMC, **guarda los cambios** antes de salir de la página. Si no, el token no queda activo y el script responderá `DMC failed: 'datosEstaciones'`.

Encuentra el código de tu estación EMA más cercana en:  
`https://climatologia.meteochile.gob.cl/application/requerimiento/producto/RE7003`

### OpenWeatherMap — Respaldo
Regístrate en [openweathermap.org](https://openweathermap.org) para obtener tu API key gratuita.  
Encuentra el ID de tu ciudad buscándola en el sitio web de OWM (el número que aparece al final de la URL de la ciudad).

> ℹ️ Una API key nueva de OWM puede tardar desde unos minutos hasta un par de horas en activarse.

---

## Configuración

> 🛑 **Importante:** el script viene con el indicativo `NOCALL`. Si no lo cambias, el servidor APRS-IS rechazará la conexión y **tu estación no saldrá al aire**. Esto es intencional, para que nadie transmita por error con el indicativo de otra estación.

Edita la sección `USER CONFIGURATION` al comienzo de `wx_chile.py`. Estas son las líneas que **debes** cambiar:

| Variable | Qué poner | Ejemplo |
|----------|-----------|---------|
| `callsign` | Tu indicativo con SSID | `"CA2JAT-13"` |
| `latitude` | Latitud de tu estación, formato `GG.MM.mmN/S` | `"30.01.94S"` |
| `longitude` | Longitud, formato `GGG.MM.mmE/W` | `"070.41.86W"` |
| `mc_usuario` | Correo con que te registraste en la DMC | `"tu@correo.com"` |
| `mc_token` | Token API de la DMC | `"a1b2c3..."` |
| `mc_estacion` | Código de la EMA más cercana | `"300046"` |
| `mc_comuna` | Nombre de tu comuna (aparece en las alertas) | `"Vicuña"` |
| `owm_api_key` | API key de OpenWeatherMap | `"a1b2c3..."` |
| `owm_map_id` | ID de tu ciudad en OWM | `"3868308"` |

Opcionales (los valores por defecto sirven para la mayoría):

```python
serverHost = "cx2sa.net"            # Servidor APRS-IS (Chile: cx2sa.net)
serverPort = 14580
every      = 30                     # Minutos entre transmisiones WX
TZ_LOCAL   = pytz.timezone("America/Santiago")
owm_lang   = "es"
ESTADO_FILE = "/opt/python-wx/estado_dia.json"   # Archivo de estado (Linux)
```

El **passcode APRS-IS se calcula automáticamente** a partir del indicativo; no necesitas ingresarlo.

### Umbrales de Alerta
```python
ALERTA_CALOR    = 35.0   # °C
ALERTA_HELADA   = 2.0    # °C
ALERTA_VIENTO   = 40.0   # km/h (ráfaga)
ALERTA_LLUVIA   = 5.0    # mm/h
```

Las alertas se evalúan con la lectura de cada ciclo y se envían **una sola vez por día y por tipo**. Por ejemplo, si a las 14:50 se supera el umbral de calor, se envía la alerta de calor y no se repite hasta el día siguiente, aunque siga haciendo calor.

### Horario de Boletines BLN
Cada estación calcula automáticamente su propio minuto de envío a partir de su indicativo. Esto evita que muchas estaciones transmitan sus boletines al mismo tiempo, reduciendo la congestión en la red APRS.

Por ejemplo:
| Indicativo | Hora BLN mañana | Hora BLN noche |
|------------|-----------------|----------------|
| CA2JAT-13  | 09:39           | 21:39          |
| CE3ABC-13  | 09:29           | 21:29          |
| XQ2EK-7    | 09:37           | 21:37          |

El boletín se envía en el primer ciclo después de esa hora, así que puede llegar hasta 30 minutos más tarde (según el intervalo `every`).

---

## 🔐 Seguridad de tus credenciales

Tu correo y token de la DMC y tu API key de OWM son **personales**.

- **No subas tu `wx_chile.py` configurado** a GitHub ni a ningún repositorio público, ni lo compartas en grupos o foros.
- Si quieres compartir tu configuración para pedir ayuda, reemplaza antes esas tres líneas por `TU_...`.
- Si una clave quedó publicada por error, **regénerala** en el sitio de la DMC o de OWM. Borrarla del archivo no basta: queda en el historial.

---

## Instalación en Linux

```bash
# Crear directorio y copiar el script
sudo mkdir -p /opt/python-wx
sudo cp wx_chile.py /opt/python-wx/

# Editar la configuración (ver sección anterior)
sudo nano /opt/python-wx/wx_chile.py

# Crear servicio systemd
sudo bash -c 'cat > /lib/systemd/system/aprs-wx.service << EOF
[Unit]
Description=APRS WX Station
After=network-online.target
Wants=network-online.target

[Service]
ExecStart=/usr/bin/python3 /opt/python-wx/wx_chile.py
WorkingDirectory=/opt/python-wx/
Environment=PYTHONUNBUFFERED=1
Restart=on-failure
RestartSec=30
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF'

sudo systemctl daemon-reload
sudo systemctl enable aprs-wx.service
sudo systemctl start aprs-wx.service
```

### Monitorear el servicio
```bash
sudo journalctl -fu aprs-wx.service
```

Una línea normal se ve así:
```
[06:03:46] [DMC] T:18.4C Max:20.7C Min:18.4C | Alerts:0 BLN:0
```
`Alerts` y `BLN` indican cuántos paquetes de ese tipo salieron **en ese ciclo**, no en el día.

### Actualizar a una nueva versión
Antes de reemplazar el script, anota tus valores de configuración (o guarda una copia del archivo):
```bash
sudo cp /opt/python-wx/wx_chile.py /opt/python-wx/wx_chile.py.bak
```
Copia la versión nueva, vuelve a ingresar tu configuración y reinicia:
```bash
sudo systemctl restart aprs-wx.service
```

> 💡 **Orange Pi / Armbian:** por defecto el registro del sistema se guarda solo en RAM y se pierde rápido. Para conservar el historial del servicio:
> ```bash
> sudo mkdir -p /var/log/journal
> sudo systemctl restart systemd-journald
> ```

---

## Instalación en Windows

Consulta la guía detallada paso a paso en [README.windows.md](README.windows.md).

---

## Formato del Paquete APRS

Paquete meteorológico (cada `every` minutos):
```
CA2JAT-13>APZ000,TCPIP*:@200603z3001.94S/07041.86W_155/001g000t065r000p000h59b10132 EMA Vicuna DMC
```

| Campo | Significado |
|-------|-------------|
| `@200603z` | Día 20, 06:03 UTC |
| `155/001` | Dirección del viento (°) / velocidad (mph) |
| `g000` | Ráfaga (mph) |
| `t065` | Temperatura en °F, redondeada (18,4 °C → 65 °F) |
| `r000` / `p000` | Lluvia última hora / últimas 24 h (centésimas de pulgada) |
| `h59` | Humedad relativa (%) |
| `b10132` | Presión en décimas de hPa (1013,2 hPa) |

Boletines diarios:
```
:BLN0     :WX Vicuna: 26.6C Max:36.0C Min:16.9C HR:33% Vmax:0km/h [DMC]
:BLN1     :Pronostico manana: TMax:30C HumMin:24.9% Vmax:34.3km/h DMC
:BLN2     :Alerta Incendio: MEDIO TMax:26C HumMin:36.5% Vmax:24.9km/h
```

Alerta meteorológica:
```
:BLN9WX   :ALERTA-WX: Calor extremo 35.5C en Vicuna
```

Para ver los boletines y alertas en tu handy o radio APRS, revisa la lista de **boletines (BLN)** del equipo.

---

## Historial de versiones

### v1.4
- **Corrección:** las alertas meteorológicas se enviaban como paquete de estado (`>`) y no se mostraban en los equipos de radio. Ahora salen como boletín `BLN9WX`.
- Las alertas se envían una vez por día y por tipo (antes podían repetirse cada hora).
- La temperatura en °F se redondea en vez de truncarse, y las temperaturas bajo 0 °F usan el formato APRS correcto (`t-05`).
- Reemplazo de `datetime.utcnow()`, obsoleto desde Python 3.12.
- El script viene con indicativo `NOCALL` y credenciales de ejemplo: hay que configurarlos antes de usarlo.

### v1.3
- Boletines BLN con horario único por indicativo.
- Nivel de riesgo de incendio desde la DMC.
- Estado persistente y reintentos de transmisión.

---

## Licencia

MIT — libre para usar, modificar y compartir. Si lo mejoras, ¡compártelo con la comunidad! 73 de CA2JAT.
