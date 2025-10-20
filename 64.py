import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

class ServicioEmail_DAAC:
    def __init__(self, email_remitente, password):
        self.email_remitente = email_remitente
        self.password = password
        self.servidor_smtp = "smtp.gmail.com"
        self.puerto = 587

    def enviar_recordatorio_devolucion_DAAC(self, email_destinatario, libro, fecha_limite, archivo_adjunto=None):
        mensaje = MIMEMultipart()
        mensaje['From'] = self.email_remitente
        mensaje['To'] = email_destinatario
        mensaje['Subject'] = f"Recordatorio de devolución: {libro}"
        cuerpo = f"Hola,\n\nTe recordamos que debes devolver el libro '{libro}' antes del {fecha_limite}.\n\nSaludos."
        mensaje.attach(MIMEText(cuerpo, 'plain'))
        if archivo_adjunto:
            with open(archivo_adjunto, 'rb') as f:
                adjunto = MIMEApplication(f.read(), Name=archivo_adjunto)
            adjunto['Content-Disposition'] = f'attachment; filename="{archivo_adjunto}"'
            mensaje.attach(adjunto)
        with smtplib.SMTP(self.servidor_smtp, self.puerto) as servidor:
            servidor.starttls()
            servidor.login(self.email_remitente, self.password)
            servidor.send_message(mensaje)
        return f"Correo enviado a {email_destinatario} sobre '{libro}'"

if __name__ == "__main__":
    servicio_email_daac = ServicioEmail_DAAC("tu_email@gmail.com", "tu_password")
    print(servicio_email_daac.enviar_recordatorio_devolucion_DAAC("destinatario@gmail.com", "1984", "2025-10-25"))
