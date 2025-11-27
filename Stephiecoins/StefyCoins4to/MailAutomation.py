import smtplib
from email.message import EmailMessage


def enviar_mail(remitente, contraseña, destinatario, asunto, mensaje):
    email = EmailMessage()
    email["From"] = remitente
    email["To"] = destinatario
    email["Subject"] = asunto
    email.set_content(mensaje)

    ## Conectarse al servidor y enviar
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()  # Cifra la conexión
                server.login(remitente, contraseña)
                server.send_message(email)
                print("✅ Correo enviado correctamente.")
    except Exception as e:
            print("⚠️ Error al enviar el correo:", e)
