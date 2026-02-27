import pyautogui
import pywhatkit
import time
import datetime
import schedule

# Nombre del grupo exactamente como aparece en WhatsApp
NOMBRE_GRUPO = "Familia"
MENSAJE = "¡Hola! Recuerden ponerle sus gotas a Tsuki 🐶❤️"

def enviar_mensaje():
    print("Abriendo WhatsApp Web...")
    pywhatkit.open_web()
    time.sleep(15)  # Espera a que cargue WhatsApp Web

    # Buscar grupo (Ctrl + f y escribir nombre)
    print(f"Buscando el grupo {NOMBRE_GRUPO}")
    pyautogui.click(400,200)
    time.sleep(1)
    pyautogui.write(NOMBRE_GRUPO)
    time.sleep(2)
    print("Localizando las cordenadas del grupo")
    x = 400
    y = 400
    time.sleep(2)
    print(f"Las cordenadas del grupo son ({x}, {y})") 
    pyautogui.click(x,y)  # Entra al grupo

    time.sleep(2)
    pyautogui.write(MENSAJE)
    pyautogui.press('enter')
    print(f"Mensaje enviado al grupo '{NOMBRE_GRUPO}'")

# Programar dos envíos al día
schedule.every().day.at("09:00").do(enviar_mensaje)  # Mañana
schedule.every().day.at("21:00").do(enviar_mensaje)  # Tarde

print("Automatización iniciada...")

while True:
    schedule.run_pending()
    time.sleep(10)
