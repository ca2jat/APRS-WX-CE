"""
APRS-WX-CE - Migrar configuracion de v1.3 / v1.4 a config.ini

Lee los valores que usted tenia escritos dentro de su wx_chile.py antiguo
y crea config.ini en la misma carpeta que este archivo.

Uso:
    python migrar_config.py RUTA_AL_wx_chile.py_ANTIGUO

Ejemplos:
    Linux:   python3 migrar_config.py /opt/python-wx/wx_chile.py.v14
    Windows: python migrar_config.py C:\\python-wx\\wx_chile.py.bak
"""
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DESTINO  = os.path.join(BASE_DIR, "config.ini")

# variable antigua -> (seccion, clave nueva)
MAPA = {
    "callsign":      ("estacion", "indicativo"),
    "latitude":      ("estacion", "latitud"),
    "longitude":     ("estacion", "longitud"),
    "serverHost":    ("estacion", "servidor"),
    "serverPort":    ("estacion", "puerto"),
    "every":         ("estacion", "intervalo_minutos"),
    "mc_usuario":    ("dmc", "usuario"),
    "mc_token":      ("dmc", "token"),
    "mc_estacion":   ("dmc", "estacion"),
    "mc_comuna":     ("dmc", "comuna"),
    "owm_api_key":   ("owm", "api_key"),
    "owm_map_id":    ("owm", "ciudad_id"),
    "owm_lang":      ("owm", "idioma"),
    "ALERTA_CALOR":  ("alertas", "calor"),
    "ALERTA_HELADA": ("alertas", "helada"),
    "ALERTA_VIENTO": ("alertas", "viento"),
    "ALERTA_LLUVIA": ("alertas", "lluvia"),
}

def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    origen = sys.argv[1]
    if not os.path.exists(origen):
        print(f"No existe el archivo: {origen}")
        sys.exit(1)
    if os.path.exists(DESTINO):
        print(f"Ya existe {DESTINO}. No se sobrescribe.")
        print("Si quiere generarlo de nuevo, borrelo o renombrelo primero.")
        sys.exit(1)

    texto = open(origen, encoding="utf-8", errors="replace").read()
    # Solo la seccion de configuracion del script antiguo (v1.3 / v1.4)
    fin = texto.find("END USER CONFIGURATION")
    if fin < 0:
        print("Ese archivo no parece un wx_chile.py v1.3 / v1.4 con configuracion")
        print("incluida (no se encontro 'END USER CONFIGURATION'). No se migra nada.")
        sys.exit(1)
    texto = texto[:fin]

    valores = {}
    for var, (sec, clave) in MAPA.items():
        m = re.search(rf'^{var}\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s#]+))', texto, re.M)
        if m:
            valores[(sec, clave)] = next(g for g in m.groups() if g is not None)

    m = re.search(r'^TZ_LOCAL\s*=\s*pytz\.timezone\(\s*["\']([^"\']+)["\']', texto, re.M)
    if m:
        valores[("estacion", "zona_horaria")] = m.group(1)
    m = re.search(r'^BLN_HORAS\s*=\s*\[([^\]]*)\]', texto, re.M)
    if m:
        valores[("bln", "horas")] = ",".join(h.strip() for h in m.group(1).split(",") if h.strip())

    if not valores:
        print("No se encontro ninguna configuracion en ese archivo.")
        sys.exit(1)

    orden = ["estacion", "dmc", "owm", "alertas", "bln"]
    lineas = ["# Generado por migrar_config.py desde " + os.path.basename(origen),
              "# NO comparta ni suba este archivo: contiene sus claves.", ""]
    for sec in orden:
        claves = [(c, v) for (s, c), v in valores.items() if s == sec]
        if claves:
            lineas.append(f"[{sec}]")
            lineas += [f"{c} = {v}" for c, v in claves]
            lineas.append("")
    with open(DESTINO, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))

    print(f"Creado: {DESTINO}")
    print(f"Se migraron {len(valores)} valores. Reviselo antes de iniciar el programa.")
    print("(archivo_estado no se migra: ahora se guarda por defecto junto al programa)")

if __name__ == "__main__":
    main()
