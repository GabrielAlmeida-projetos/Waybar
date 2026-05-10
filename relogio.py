import datetime
import json
import os 
import subprocess

# Configurando os Wallpapers
wallpapers = {
    "madrugada":"/home/dias/Imagens/madrugada.png",
    "manha": "/home/dias/Imagens/manha.png",
    "tarde": "/home/dias/Imagens/tarde.png",
    "noite": "/home/dias/Imagens/madrugada.png"
}


agora = datetime.datetime.now()
h = agora.hour
# Formata a hora para o texto da barra
hora_texto = agora.strftime("%H:%M")

# Define a classe baseada na hora (Cobrindo as 24h)
if 0 <= h < 6:
    cl = "madrugada"
elif 6 <= h < 12:
    cl = "manha"
elif 12 <= h < 18:
    cl = "tarde"
else:
    cl = "noite"

# O pulo do gato: imprime APENAS o JSON, sem espaços extras
print(json.dumps({"text": hora_texto, "class": cl}))