#models.py
from dataclasses import dataclass

@dataclass
class User:
    """class to save the user information"""
    name: str
    surname: str
    company_name: str
    email: str
    file_allegated: str
    
    def __post_init__(self):
        if "@" not in self.email:
            raise ValueError("Invalid Mail")

@dataclass
class Signature:
    """Class to save the signature information"""
    text_before: str  
    text_after: str   
    logo_path: str = None
    
    def as_html(self) -> str:
        html_before = self.text_before.replace("\n", "<br>")
        html_after = self.text_after.replace("\n", "<br>")
        
        if self.logo_path:
            return f"""
            <br><hr style="border: 0; border-top: 1px solid #eee; margin: 20px 0;"><br>
            <div style="font-family: 'Helvetica', Arial, sans-serif; color: #333; line-height: 1.4;">
                <p style="margin: 0 0 12px 0; font-size: 14px; font-weight: bold;">{html_before}</p>
                
                <img src="cid:logo_signature" 
                     width="180" 
                     style="display: block; width: 180px; max-width: 180px; height: auto; border: 0;">
                
                <p style="margin: 12px 0 0 0; font-size: 11px; color: #999; letter-spacing: 0.5px;">{html_after}</p>
            </div>
            """
        return f'<br><hr><br>{html_before}<br><br>{html_after}'

@dataclass
class Mail:
    """Class to save the mail information"""
    subject: str
    body_content: str 
    signature: Signature
    attachment_path: str = None

    def get_html_version(self) -> str:
        formatted_body = self.body_content.replace("\n", "<br>")
        return f"""
        <html>
            <body>
                <div class="content">{formatted_body}</div>
                <div class="signature">{self.signature.as_html()}</div>
            </body>
        </html>
        """
    
@dataclass
class MailConfig:
    path_source: str
    subject_path: str
    template_path: str
    signature_path: str
    logo_path: str
    


