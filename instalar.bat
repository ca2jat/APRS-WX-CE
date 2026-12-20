@echo off
title APRS-WX-CE Instalador
color 0A
echo.
echo  ================================================
echo   APRS-WX-CE - Instalador para Windows
echo   Estacion Meteorologica APRS para Chile
echo   by CA2JAT - Valle de Elqui
echo  ================================================
echo.

echo [1/4] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo  ERROR: Python no esta instalado.
    echo.
    echo  Instale Python desde https://www.python.org/downloads/
    echo  IMPORTANTE: marque la casilla "Add Python to PATH"
    echo  durante la instalacion.
    echo.
    pause
    start https://www.python.org/downloads/
    exit /b 1
)
python --version
echo  Python encontrado OK

echo.
echo [2/4] Creando carpeta C:\python-wx ...
if not exist "C:\python-wx" mkdir "C:\python-wx"
echo  Carpeta lista OK

echo.
echo [3/4] Copiando archivos...
if not exist "wx_chile.py" (
    echo  ERROR: no se encuentra wx_chile.py
    echo  Ejecute instalar.bat desde la carpeta descargada.
    pause
    exit /b 1
)
if exist "C:\python-wx\wx_chile.py" (
    copy /Y "C:\python-wx\wx_chile.py" "C:\python-wx\wx_chile.py.bak" >nul
    echo  Respaldo de la version anterior: C:\python-wx\wx_chile.py.bak
)
copy /Y wx_chile.py "C:\python-wx\wx_chile.py" >nul
copy /Y iniciar.bat "C:\python-wx\iniciar.bat" >nul
copy /Y config.ini.ejemplo "C:\python-wx\config.ini.ejemplo" >nul
copy /Y migrar_config.py "C:\python-wx\migrar_config.py" >nul
echo  Archivos copiados OK

if exist "C:\python-wx\config.ini" (
    echo  Su config.ini se conserva sin cambios.
) else (
    if exist "C:\python-wx\wx_chile.py.bak" (
        echo  Migrando su configuracion anterior a config.ini ...
        python "C:\python-wx\migrar_config.py" "C:\python-wx\wx_chile.py.bak"
    )
)
if not exist "C:\python-wx\config.ini" (
    copy /Y config.ini.ejemplo "C:\python-wx\config.ini" >nul
    echo  Creado C:\python-wx\config.ini desde el ejemplo.
)

echo.
echo [4/4] Instalando dependencias (puede tardar unos minutos)...
python -m pip install requests pytz
if errorlevel 1 (
    echo.
    echo  ERROR instalando dependencias.
    echo  Intente manualmente: python -m pip install requests pytz
    pause
    exit /b 1
)
echo  Dependencias instaladas OK

echo.
echo  Creando inicio automatico con Windows...
set "STARTUP=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
copy /Y iniciar.bat "%STARTUP%\APRS-WX-CE.bat" >nul
echo  Inicio automatico OK

echo.
echo  ================================================
echo   Instalacion completada
echo  ================================================
echo.
findstr /R /C:"^indicativo *= *NOCALL" "C:\python-wx\config.ini" >nul
if not errorlevel 1 (
    echo  FALTA CONFIGURAR SU ESTACION.
    echo  Se abrira C:\python-wx\config.ini en el Bloc de notas.
    echo  Complete indicativo, ubicacion, token DMC y API key OWM,
    echo  guarde con Ctrl+S y cierre el Bloc de notas.
    echo.
    pause
    notepad "C:\python-wx\config.ini"
    echo.
)
echo  Para iniciar ejecute C:\python-wx\iniciar.bat
echo.
pause
