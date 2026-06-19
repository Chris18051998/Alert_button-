import time
import urllib.request
import json
import RPi.GPIO as GPIO

# Configuración del botón
GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

# Configuración de Telegram
url = "https://api.telegram.org/bot8501186011:AAFIPN-Zr_Yi_L7Y8aQY9xBW5Nz8pcDQdhk/sendMessage"
payload = {"chat_id": "7791080882", "text": "hola chris"}
data = json.dumps(payload).encode('utf-8')

req = urllib.request.Request(
    url, 
    data=data, 
    headers={'Content-Type': 'application/json'},
    method='POST'
)

print("Sistema listo. Presiona el botón... (Ctrl+C para salir)")

try:
    while True:
        if GPIO.input(7) == GPIO.HIGH:
            print("¡Botón presionado! Enviando...")
            urllib.request.urlopen(req)  # Envía el mensaje
            time.sleep(2.0)              # Cooldown para evitar spam
            
        time.sleep(0.5)                  # Pausa de 0.5 segundos

except KeyboardInterrupt:
    print("\nPrograma detenido correctamente.")
    GPIO.cleanup()
