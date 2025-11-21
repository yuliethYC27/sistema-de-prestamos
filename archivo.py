import json
import json
import os

ARCHIVO = "prestamos.json"

def cargar_datos():
    if not os.path.exists(ARCHIVO):
        return {"prestamos": []}

    with open(ARCHIVO, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except:
            return {"prestamos": []}

def guardar_datos(data):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)