# APRS-WX-CE 🌤️

**Estación Meteorológica APRS para Chile**

[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Versión](https://img.shields.io/badge/versión-1.5-blue.svg)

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

- Python 3.8 o superior
- Raspberry Pi / Orange Pi / cualquier SBC con Linux (o Windows)
- Conexión a internet
- Indicativo de radioaficionado

```bash
sudo apt update
sudo apt install python3-requests python3-pytz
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

Desde la v1.5 la configuración de su estación va en un archivo aparte, **`config.ini`**, en la misma carpeta que `wx_chile.py`. Así puede actualizar el programa sin perder su configuración, y sus claves nunca quedan dentro del script.

```bash
cp config.ini.ejemplo config.ini
nano config.ini
```

> 🛑 **Importante:** `config.ini.ejemplo` trae el indicativo `NOCALL`. Si no lo cambia, el programa se detiene al iniciar con un mensaje de error, para que nadie transmita por error con el indicativo de otra estación.

Estos son los valores que **debe** completar:

| Sección | Clave | Qué poner | Ejemplo |
|---------|-------|-----------|---------|
| `[estacion]` | `indicativo` | Su indicativo con SSID | `CA2JAT-13` |
| `[estacion]` | `latitud` | Formato `GG.MM.mmN/S` | `30.01.94S` |
| `[estacion]` | `longitud` | Formato `GGG.MM.mmE/W` | `070.41.86W` |
| `[dmc]` | `usuario` | Correo con que se registró en la DMC | `tu@correo.com` |
| `[dmc]` | `token` | Token API de la DMC | `a1b2c3...` |
| `[dmc]` | `estacion` | Código de la EMA más cercana | `300046` |
| `[dmc]` | `comuna` | Su comuna (aparece en boletines y alertas) | `Vicuña` |
| `[owm]` | `api_key` | API key de OpenWeatherMap | `a1b2c3...` |
| `[owm]` | `ciudad_id` | ID de su ciudad en OWM | `3868308` |

Los valores van **sin comillas**. El resto de las claves (servidor, puerto, intervalo, zona horaria, umbrales y horas de BLN) tienen valores por defecto que sirven para la mayoría.

El **passcode APRS-IS se calcula automáticamente** a partir del indicativo; no necesita ingresarlo.

Al iniciar, el programa revisa la configuración y, si algo está mal (falta `config.ini`, indicativo `NOCALL`, coordenadas con formato incorrecto), muestra un mensaje claro y se detiene.

### Umbrales de Alerta
En `config.ini`, sección `[alertas]`:
```ini
calor  = 35.0   # °C
helada = 2.0    # °C
viento = 40.0   # km/h (ráfaga)
lluvia = 5.0    # mm/h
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

El boletín se envía en el primer ciclo después de esa hora, así que puede llegar hasta 30 minutos más tarde (según `intervalo_minutos`).

---

## 🔐 Seguridad de tus credenciales

Tu correo y token de la DMC y tu API key de OWM son **personales**.

- **No subas tu `config.ini`** a GitHub ni a ningún repositorio público, ni lo compartas en grupos o foros. El repositorio incluye un `.gitignore` que lo excluye.
- Si quieres compartir tu configuración para pedir ayuda, reemplaza antes `usuario`, `token` y `api_key` por `TU_...`.
- Los mensajes de error del programa ocultan automáticamente tus claves (`***`), así que puedes compartir los logs.
- Si una clave quedó publicada por error, **regénerala** en el sitio de la DMC o de OWM. Borrarla del archivo no basta: queda en el historial.

---

## Instalación en Linux

```bash
# Crear directorio y copiar los archivos
sudo mkdir -p /opt/python-wx
sudo cp wx_chile.py config.ini.ejemplo migrar_config.py /opt/python-wx/

# Crear y editar la configuración (ver sección anterior)
sudo cp /opt/python-wx/config.ini.ejemplo /opt/python-wx/config.ini
sudo nano /opt/python-wx/config.ini
sudo chmod 600 /opt/python-wx/config.ini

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
Desde la v1.5 basta con reemplazar `wx_chile.py`: su `config.ini` no se toca.
```bash
sudo cp wx_chile.py /opt/python-wx/
sudo systemctl restart aprs-wx.service
```

#### Si viene de la v1.3 o v1.4
En esas versiones la configuración estaba dentro de `wx_chile.py`. El script `migrar_config.py` la copia a `config.ini` automáticamente:
```bash
cd /opt/python-wx
sudo cp wx_chile.py wx_chile.py.v14                 # respaldo de la versión anterior
sudo cp ~/APRS-WX-CE/wx_chile.py ~/APRS-WX-CE/config.ini.ejemplo ~/APRS-WX-CE/migrar_config.py .
sudo python3 migrar_config.py wx_chile.py.v14       # crea config.ini con sus valores
sudo chmod 600 config.ini
cat config.ini                                      # revise que esté todo
sudo systemctl restart aprs-wx.service
```
(ajuste `~/APRS-WX-CE` a la carpeta donde descargó la versión nueva)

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

Paquete meteorológico (cada `intervalo_minutos`, por defecto 30):
```
CA2JAT-13>APZ000,TCPIP*:@200603z3001.94S/07041.86W_155/001g000t065r000p000h59b10132L000 EMA Vicuna DMC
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
| `L000` | Radiación solar (W/m²; 0 de noche) |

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

### v1.5
- La configuración pasa a un archivo aparte, `config.ini`. Actualizar el programa ya no borra la configuración, y las claves nunca quedan en el script.
- `migrar_config.py` copia automáticamente la configuración de la v1.3 / v1.4.
- Al iniciar se valida la configuración (indicativo `NOCALL`, formato de coordenadas) con mensajes claros.
- El archivo de estado se guarda por defecto junto al programa: ya no hay que cambiar la ruta en Windows.
- **Corrección:** el reinicio diario de máxima y mínima ocurría después de procesar la primera lectura del día, que se perdía (a medianoche el log mostraba `Max:-99.0C Min:99.0C`).
- **Corrección:** una alerta enviada podía repetirse si el servicio se reiniciaba antes del ciclo siguiente.
- **Corrección:** humedad en formato APRS de 2 dígitos (`h00` = 100 %, `h05` = 5 %).
- **Corrección:** sobraba un `0` después del campo de luminosidad (`L9990` → `L999`).
- Los mensajes de error ocultan las credenciales (`***`).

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
