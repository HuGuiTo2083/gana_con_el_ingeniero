import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuración de Gmail
GMAIL_EMAIL = 'hug.huhm@gmail.com'
GMAIL_APP_PASSWORD = 'oxez ajke ptro uqfa'

def test_email():
    try:
        print("Probando envío de correo...")
        print(f"Email: {GMAIL_EMAIL}")
        print(f"App Password: {'*' * len(GMAIL_APP_PASSWORD)}")
        
        # Crear mensaje de prueba
        msg = MIMEMultipart()
        msg['From'] = GMAIL_EMAIL
        msg['To'] = GMAIL_EMAIL  # Enviar a sí mismo para probar
        msg['Subject'] = "Prueba de correo - Gana con el Ingeniero"
        
        body = """
        <h2>Prueba de correo</h2>
        <p>Este es un correo de prueba para verificar que el sistema de envío funciona correctamente.</p>
        <p>Si recibes este correo, significa que la configuración está bien.</p>
        """
        
        msg.attach(MIMEText(body, 'html'))
        
        # Configurar servidor SMTP
        print("Conectando a Gmail SMTP...")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        print("Iniciando sesión...")
        server.login(GMAIL_EMAIL, GMAIL_APP_PASSWORD)
        
        # Enviar correo
        print("Enviando correo de prueba...")
        text = msg.as_string()
        server.sendmail(GMAIL_EMAIL, GMAIL_EMAIL, text)
        server.quit()
        
        print("✅ Correo de prueba enviado exitosamente!")
        return True
        
    except Exception as e:
        print(f"❌ Error enviando correo: {e}")
        return False

if __name__ == "__main__":
    test_email()
