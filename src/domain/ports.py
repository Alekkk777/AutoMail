#ports.py
from typing import Protocol
from src.domain.models import Mail, User

class EmailSender(Protocol):
    def send_email(self, recipient: User, message: Mail) -> bool:
        """Sends an email to the specified recipient."""
        ...

class RecipientProvider(Protocol):
    def get_recipients(self, source_identifier: str) -> list[User]:
        """Retrieves a list of email recipients."""
        ...

class TemplateProvider(Protocol):
    def get_template(self, source: str) -> str:
        ...