# InitSendEmail.py
from src.domain.models import MailConfig
from src.application.services import EmailService
from src.infrastructure.adapters.ReadCsv import CSVRecipientAdapter
from src.infrastructure.adapters.SendEmail import EmailAdapter
from src.infrastructure.adapters.ReadTxt import TxtTemplateAdapter
import os
from dotenv import load_dotenv

load_dotenv()

def run_app():
    csv_reader = CSVRecipientAdapter()
    email_sender = EmailAdapter(
        smtp_server=os.getenv("SMTP_SERVER"),
        smtp_port=int(os.getenv("SMTP_PORT")),
        username=os.getenv("SMTP_USERNAME"),
        password=os.getenv("SMTP_PASSWORD")
    )

    template_reader = TxtTemplateAdapter()

    service = EmailService(
        email_sender,
        csv_reader,
        template_reader)


    print("Avvio automazione email...")

    config = MailConfig(
            path_source="resources/recipients.csv",
            subject_path="resources/resources_mail_v1/subjects_template_mail1.txt",
            template_path="resources/resources_mail_v1/body_template_mail1.txt",
            signature_path="resources/signature_resources/signature.txt",
            logo_path="resources/signature_resources/logo.jpeg")

    results = service.execute_mass_mailing(config)

    for email, success in results.items():
        stato = "Inviata" if success else "FALLITA"
        print(f"[{stato}] -> {email}")

if __name__ == "__main__":
    run_app()