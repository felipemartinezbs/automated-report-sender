import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from dotenv import load_dotenv

load_dotenv()

class EmailSender:
    """Envia el reporte PDF por correo electronico usando Gmail SMTP."""
    
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = os.getenv("SENDER_EMAIL", "demo@example.com")
        self.sender_password = os.getenv("SENDER_PASSWORD", "demo_password")
    
    def send_report(self, recipient: str, pdf_path: str, subject: str = "Reporte Ejecutivo de Ventas"):
        """Envia un email con el PDF adjunto."""
        
        # Verificar si estamos en modo demo
        if self.sender_email == "demo@example.com":
            print("\n" + "=" * 60)
            print("  [SIMULACION] Envio de Email")
            print("=" * 60)
            print(f"  De:      {self.sender_email}")
            print(f"  Para:    {recipient}")
            print(f"  Asunto:  {subject}")
            print(f"  Adjunto: {pdf_path}")
            print(f"  Estado:  SIMULADO (configura las variables de entorno")
            print(f"           SENDER_EMAIL y SENDER_PASSWORD en un archivo .env")
            print(f"           para enviar emails reales con Gmail).")
            print("=" * 60)
            return True
        
        # Construir el email
        msg = MIMEMultipart()
        msg['From'] = self.sender_email
        msg['To'] = recipient
        msg['Subject'] = subject
        
        # Cuerpo del email en HTML
        body = """
        <html>
        <body style="font-family: Arial, sans-serif; color: #2C3E50;">
            <h2>Reporte Ejecutivo de Ventas</h2>
            <p>Estimado/a,</p>
            <p>Adjunto encontrara el reporte ejecutivo de ventas generado automaticamente 
            por nuestro sistema de Business Intelligence.</p>
            <p>El documento incluye:</p>
            <ul>
                <li>KPIs principales del periodo</li>
                <li>Graficos de rendimiento por sucursal y categoria</li>
                <li>Tendencia mensual de ingresos</li>
                <li>Ranking de los mejores vendedores</li>
            </ul>
            <br>
            <p style="color: #7F8C8D; font-size: 12px;">
                Este es un email generado automaticamente por el sistema de reportes.<br>
                Desarrollado con Python por Felipe Martinez.
            </p>
        </body>
        </html>
        """
        msg.attach(MIMEText(body, 'html'))
        
        # Adjuntar el PDF
        with open(pdf_path, 'rb') as f:
            pdf_attachment = MIMEApplication(f.read(), _subtype='pdf')
            pdf_attachment.add_header('Content-Disposition', 'attachment', filename=os.path.basename(pdf_path))
            msg.attach(pdf_attachment)
        
        # Enviar el email
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            server.sendmail(self.sender_email, recipient, msg.as_string())
            server.quit()
            print(f"Email enviado exitosamente a {recipient}")
            return True
        except Exception as e:
            print(f"Error al enviar email: {e}")
            return False

if __name__ == "__main__":
    sender = EmailSender()
    sender.send_report("gerente@empresa.com", "reports/reporte_ejecutivo.pdf")
