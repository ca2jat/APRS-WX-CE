# APRS-WX-CE en Windows 🪟

Guía de instalación paso a paso para usuarios Windows.
No se requiere experiencia previa con Python ni con la línea de comandos.

---

## Requisitos

- Windows 10 / 11 (en Windows 7 / 8 ver la nota del Paso 1)
- Conexión a internet
- Indicativo de radioaficionado
- Cuenta gratuita en [climatologia.meteochile.gob.cl](https://climatologia.meteochile.gob.cl) (datos de la DMC)
- Cuenta gratuita en [openweathermap.org](https://openweathermap.org) (respaldo si la DMC falla)

---

## Paso 1 — Instalar Python

1. Abra el navegador y vaya a: https://www.python.org/downloads/
2. Haga click en el botón amarillo **Download Python 3.x.x** y abra el archivo descargado.
3. **MUY IMPORTANTE:** antes de presionar *Install Now*, marque la casilla **"Add Python to PATH"** que está en la parte inferior de la ventana.
4. Presione **Install Now**, espere a que termine y presione **Close**.

> **Windows 7 / 8:** las versiones actuales de Python ya no funcionan en estos sistemas. Descargue **Python 3.8** (la última compatible) desde https://www.python.org/downloads/windows/ buscando "Python 3.8" en la lista.

Para verificar la instalación:

1. Presione las teclas **Windows + R**, escriba `cmd` y presione Enter.
2. En la ventana negra escriba lo siguiente y presione Enter:

```
python --version
```

Debe responder algo como `Python 3.12.0`.

---

## Paso 2 — Descargar APRS-WX-CE

1. Vaya a: https://github.com/ca2jat/APRS-WX-CE
2. Haga click en el botón verde **Code** y luego en **Download ZIP**.
3. Guarde el archivo en el escritorio, haga click derecho sobre él y elija **Extraer todo → Extraer**.
4. Se creará la carpeta **APRS-WX-CE-main** en el escritorio.

---

## Paso 3 — Obtener el token de la DMC

1. Vaya a https://climatologia.meteochile.gob.cl y cree una cuenta con su correo.
2. Ingrese a su cuenta y anote su **Token API** (una cadena de letras y números).
   Si genera o cambia el token, **guarde los cambios antes de salir de la página**; si no, el token no queda activo.
3. Para encontrar la estación EMA más cercana, busque su ubicación en el visor de estaciones de la DMC y anote el código de 6 dígitos (ejemplo: `300046` corresponde a Vicuña).

---

## Paso 4 — Obtener la API key de OpenWeatherMap

Se usa solo como respaldo cuando la DMC no está disponible.

1. Vaya a https://openweathermap.org y presione **Sign Up**.
2. Una vez registrado, abra su perfil → **My API Keys** y anote la clave.
   Una clave nueva puede tardar desde unos minutos hasta un par de horas en activarse.
3. Busque su ciudad en el sitio. El número al final de la URL es el ID de su ciudad (ejemplo: `3871336` es Santiago).

---

## Paso 5 — Instalar

1. En la carpeta **APRS-WX-CE-main** haga doble click en **instalar.bat**.
2. Si Windows muestra una advertencia de seguridad, presione **Más información → Ejecutar de todas formas**.
3. Verá el avance en una ventana negra. El instalador crea la carpeta `C:\python-wx`, copia los archivos, instala las dependencias (`requests` y `pytz`) y agrega el inicio automático con Windows.
4. Al terminar, si su estación aún no está configurada, **se abrirá el archivo `config.ini` en el Bloc de notas**. Siga con el Paso 6.

---

## Paso 6 — Configurar su estación

La configuración va en el archivo **`C:\python-wx\config.ini`**. Si no se abrió solo, haga click derecho sobre él → **Abrir con** → **Bloc de notas**.

> 🛑 **Importante:** el archivo viene con el indicativo `NOCALL`. Si no lo cambia, el programa no arranca y le mostrará un mensaje de error.

Cambie solo lo que está después del signo `=`, **sin comillas**:

```ini
[estacion]
indicativo = CE1XXX-13
latitud  = 33.27.00S
longitud = 070.39.60W

[dmc]
usuario  = su@correo.com
token    = SU_TOKEN
estacion = 300046
comuna   = Su Comuna

[owm]
api_key   = SU_API_KEY
ciudad_id = 3871336
```

Las demás líneas (servidor, umbrales de alerta, horas de los boletines) puede dejarlas como están.

Guarde con **Ctrl+S** y cierre el Bloc de notas. Si el Bloc de notas le pregunta por la **codificación**, elija **UTF-8**. En Windows 7 / 8 use **Archivo → Guardar como** y en "Codificación" elija **UTF-8**.

Ya **no** es necesario cambiar la ruta del archivo de estado: se guarda automáticamente en `C:\python-wx`.

### ¿Cómo escribo mi latitud y longitud?

El formato es grados, minutos enteros y centésimas de minuto, separados por puntos.
Ejemplo para Santiago (-33.45°, -70.66°):

```
latitud  = 33.27.00S
longitud = 070.39.60W
```

Para convertir: la parte decimal de los grados se multiplica por 60. Por ejemplo, 0,66° × 60 = 39,60 minutos.
Puede obtener sus coordenadas exactas en Google Maps con click derecho sobre su ubicación.

### 🔐 Cuide sus claves

Su correo, el token de la DMC y la API key de OWM son personales y están en `config.ini`. **No comparta ese archivo** en grupos, foros ni repositorios. Si necesita pedir ayuda, puede copiar los mensajes de la ventana del programa: las claves aparecen ocultas como `***`.

---

## Paso 7 — Iniciar APRS-WX-CE

1. Abra la carpeta `C:\python-wx` y haga doble click en **iniciar.bat**.
2. Se abrirá una ventana negra con los mensajes del programa (en inglés):

```
[09:12:05] APRS-WX-CE v1.5 starting... (CE1XXX-13)
[09:12:05] BLN scheduled at: 09:15 and 21:15 (offset 15 min based on callsign)
[OK] Packet 1/1: CE1XXX-13>APZ000,TCPIP*:@...
[09:12:08] [DMC] T:22.5C Max:22.5C Min:10.2C | Alerts:0 BLN:0
```

La hora entre corchetes al comienzo de cada línea está en **UTC** (hora de Chile + 3 o + 4 según el horario). Es normal.

**No cierre esa ventana.** Si la cierra, el programa se detiene. Puede minimizarla.

---

## Inicio automático con Windows

El instalador deja una copia de `iniciar.bat` en la carpeta de inicio de Windows, de modo que APRS-WX-CE arranca solo al encender el computador.

- Para verificarlo: presione **Windows + R**, escriba `shell:startup` y presione Enter. Debe aparecer el archivo **APRS-WX-CE.bat**.
- Para desactivar el inicio automático, elimine ese archivo.

---

## Actualizar a una nueva versión

1. Descargue la versión nueva (Paso 2).
2. Ejecute **instalar.bat** desde la carpeta descargada.

Su `config.ini` **se conserva**: la actualización no borra su configuración.

**Si viene de la v1.3 o v1.4** (cuando la configuración estaba dentro de `wx_chile.py`), el instalador guarda la versión anterior como `wx_chile.py.bak` y **copia automáticamente su configuración a `config.ini`**. Ábralo con el Bloc de notas para revisar que esté todo antes de iniciar.

---

## ¿A qué hora salen mis boletines BLN?

Cada estación calcula un minuto de envío propio a partir de su indicativo, para que no todas transmitan a las 09:00 y 21:00 en punto y se congestione la red. El horario es siempre el mismo para su indicativo.

El programa lo muestra al iniciar, en la línea **"BLN scheduled at"**. También puede calcularlo antes en `cmd` con este comando (cambie `CE1XXX13` por su indicativo **en mayúsculas y sin el guión**):

```
python -c "cs='CE1XXX13'; o=sum(ord(c)*(i+1) for i,c in enumerate(cs))%56; print('BLN manana: 09:%02d' % o); print('BLN noche:  21:%02d' % o)"
```

El boletín sale en la primera transmisión después de esa hora, así que puede llegar hasta 30 minutos más tarde.

---

## Qué transmite el programa

| Paquete | Contenido |
|---------|-----------|
| WX (cada 30 min) | Temperatura, humedad, presión, viento, lluvia y radiación solar de la EMA de la DMC |
| BLN0 | Resumen del día: temperatura actual, máxima, mínima, humedad y viento máximo |
| BLN1 | Pronóstico de mañana: temperatura máxima, humedad mínima y viento máximo |
| BLN2 | Alerta de incendio: nivel BAJO, MEDIO, ALTO o EXTREMO |
| BLN9WX | Alertas meteorológicas, solo si se superan los umbrales: calor, helada, viento fuerte o lluvia intensa |

Las alertas `BLN9WX` se envían **una sola vez por día y por tipo**. Para verlas en su handy o radio APRS, revise la lista de **boletines (BLN)** del equipo.

Umbrales de alerta por defecto (modificables en `config.ini`, sección `[alertas]`):

| Alerta | Umbral |
|--------|--------|
| Calor extremo | `calor = 35.0` °C |
| Riesgo de helada | `helada = 2.0` °C |
| Viento fuerte | `viento = 40.0` km/h |
| Lluvia intensa | `lluvia = 5.0` mm/h |

---

## Solución de problemas

**"Python no esta instalado"**
Vuelva al Paso 1. Si instaló Python sin marcar "Add Python to PATH", desinstálelo y vuelva a instalarlo marcando esa casilla.

**"Error instalando dependencias"**
Abra `cmd` como administrador y ejecute: `python -m pip install requests pytz`

**La ventana se abre y se cierra de inmediato, o muestra un error al iniciar**
Hay un error en la configuración. Abra `cmd` y ejecute:
```
cd C:\python-wx
python wx_chile.py
```
El error aparecerá en pantalla. Si dice **"ERROR DE CONFIGURACION"**, el mensaje indica exactamente qué corregir en `config.ini` (por ejemplo, indicativo `NOCALL` o coordenadas con formato incorrecto). Otra causa común es haber guardado `config.ini` como "ANSI" en vez de UTF-8 (ver Paso 6).

**Aparece "DMC failed ... -> OWM fallback"**
El programa está usando OpenWeatherMap como respaldo. Revise el correo, el token y el código de estación de la DMC. Si acaba de cambiar el token, verifique que lo guardó en la página de la DMC.

**Aparece "General error"**
Fallaron la DMC y OpenWeatherMap al mismo tiempo. Revise también la API key de OWM (una clave nueva puede tardar en activarse) y su conexión a internet.

**No aparece nada en aprs.fi**
Revise el indicativo y el formato de las coordenadas en `config.ini`. Espere hasta 30 minutos para la primera transmisión.

**Los BLN no salen a la hora esperada**
Verifique que el reloj y la zona horaria del computador estén correctos (hora de Chile).

---

## Más información

- Proyecto: https://github.com/ca2jat/APRS-WX-CE
- Consultas: abra un issue en GitHub o escriba por APRS a CA2JAT

---

*73 de CA2JAT 🇨🇱 — Valle de Elqui*
