import smtplib
from email.message import EmailMessage
import mimetypes 
import os

from src.domain.ports import EmailSender
from src.domain.models import Mail, User

class EmailAdapter:
    def __init__(self, smtp_server: str, smtp_port: int, username: str, password: str):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password

    def send_email(self, recipient: User, message: Mail) -> bool:
        try:
            msg = EmailMessage()
            msg['Subject'] = message.subject
            msg['From'] = self.username
            msg['To'] = recipient.email

  
            msg.set_content(message.body_content)

 
            msg.add_alternative(message.get_html_version(), subtype='html')


            if message.signature.logo_path and os.path.exists(message.signature.logo_path):
                with open(message.signature.logo_path, 'rb') as img:
                    msg.get_payload()[1].add_related(
                        img.read(),
                        maintype='image',
                        subtype='png', 
                        cid='logo_signature' 
                    )


            if message.attachment_path and os.path.exists(message.attachment_path):
                with open(message.attachment_path, 'rb') as f:
                    file_data = f.read()
                    file_name = os.path.basename(message.attachment_path)
                    ctype, _ = mimetypes.guess_type(message.attachment_path)
                    if ctype is None:
                        ctype = 'application/octet-stream'
                    maintype, subtype = ctype.split('/', 1)
                    
                    msg.add_attachment(
                        file_data, 
                        maintype=maintype, 
                        subtype=subtype, 
                        filename=file_name
                    )

            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port) as server:
                server.login(self.username, self.password)
                server.send_message(msg)
            
            return True

        except Exception as e:
            print(f"Errore critico invio a {recipient.email}: {str(e)}")
            return False