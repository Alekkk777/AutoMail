import random
import time
from src.domain.ports import EmailSender, RecipientProvider, TemplateProvider
from src.domain.models import Mail, MailConfig, User, Signature  

class EmailService:
    def __init__(self, email_sender: EmailSender, recipient_provider: RecipientProvider, template_provider: TemplateProvider):
        self.email_sender = email_sender
        self.recipient_provider = recipient_provider
        self.template_provider = template_provider

    def execute_mass_mailing(self, config: MailConfig) -> dict[str, bool]:

        subject_raw = self.template_provider.get_template(config.subject_path).strip()
        template_raw = self.template_provider.get_template(config.template_path)
        
  
        full_signature_text = self.template_provider.get_template(config.signature_path)
    

        parts = full_signature_text.split("---")
        top_text = parts[0].strip()
        bottom_text = parts[1].strip() if len(parts) > 1 else ""


        my_signature = Signature(
            text_before=top_text,
            text_after=bottom_text,
            logo_path=config.logo_path
        )

        recipients = self.recipient_provider.get_recipients(config.path_source)
        results = {}

        for recipient in recipients:
            try:

                subject = subject_raw.format(
                    name=recipient.name,
                    company_name=recipient.company_name
                )

                body = template_raw.format(
                    name=recipient.name, 
                    surname=recipient.surname, 
                    company_name=recipient.company_name
                )

                user_mail_to_send = Mail(
                    subject=subject, 
                    body_content=body, 
                    signature=my_signature,
                    attachment_path=recipient.file_allegated
                )
                
                success = self.email_sender.send_email(recipient, user_mail_to_send)
                results[recipient.email] = success

                if success:
                    time.sleep(random.uniform(3, 6))
                    
            except Exception as e:
                print(f"Errore critico per {recipient.email}: {e}")
                results[recipient.email] = False
                
        return results