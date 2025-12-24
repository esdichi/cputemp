import pygetwindow as gw
import pyautogui
import subprocess
import time
import os
import glob
import pandas as pd

TITULO_VENTANA = "CPU Temp"
RUTA_PROGRAMA = r"C:\Program Files (x86)\CPUTemp\CPUTemp.exe"


ventanas = gw.getWindowsWithTitle(TITULO_VENTANA)

if ventanas:
    print("La aplicación ya está abierta")
    ventana = ventanas[0]
    ventana.activate()
else:
    print("La aplicación no está abierta, lanzándola...")
    
    subprocess.Popen(RUTA_PROGRAMA)
    

time.sleep(15)
    
ventanas = gw.getWindowsWithTitle(TITULO_VENTANA)
if ventanas:
    ventanas[0].activate()


pyautogui.moveTo(500, 500)
time.sleep(2)

boton = pyautogui.locateOnScreen("boton1.png", confidence=0.7)
if boton:
    pyautogui.click(pyautogui.center(boton))
else:
    print("Botón1 no encontrado")
time.sleep(5)

boton = pyautogui.locateOnScreen("boton2.png", confidence=0.7)
if boton:
    pyautogui.click(pyautogui.center(boton))
else:
    print("Botón2 no encontrado")
time.sleep(5)

boton = pyautogui.locateOnScreen("boton3.png", confidence=0.7)
if boton:
    pyautogui.click(pyautogui.center(boton))
else:
    print("Botón3 o encontrado")
time.sleep(5)

if ventanas:
    ventanas[0].close()

time.sleep(3)


DIRECTORIO = r"C:\Users\equipo\Downloads"

csvs = glob.glob(os.path.join(DIRECTORIO, "*.csv"))

if not csvs:
    raise FileNotFoundError("No se encontraron archivos CSV")


csv_mas_reciente = max(csvs, key=os.path.getmtime)

df = pd.read_csv(csv_mas_reciente, sep=";", encoding="latin1")

temp_texto = df.loc[df["Name"] == "Core (Tdie)", "Current"].values[0]

temperatura = int(temp_texto.replace("°C", "").strip())


print(temperatura)

