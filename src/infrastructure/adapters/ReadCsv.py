#ReadCsv.py - adapter
import csv
from src.domain.models import User
from src.domain.ports import RecipientProvider

class CSVRecipientAdapter:
    def get_recipients(self, path_identifier: str) -> list[User]:
        recipients = []
        with open(path_identifier, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                try:
                    user = User(
                        name=row['name'],
                        surname=row['surname'],
                        company_name=row['company_name'],
                        email=row['email'],
                        file_allegated=row['file_allegated']
                    )
                    recipients.append(user)
                except ValueError as e:
                    print(f"Skipping invalid entry: {row}. Error: {e}")
        return recipients
            