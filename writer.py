# writer.py
import pandas as pd

def guardar_csv(ruta: str, datos: list[dict]):
    df = pd.DataFrame(datos)
    df.to_csv(ruta, index=False, encoding="utf-8")

def guardar_excel(ruta: str, datos: list[dict]):
    df = pd.DataFrame(datos)
    df.to_excel(ruta, index=False, engine="openpyxl")