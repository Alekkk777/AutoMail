#ReadTxt.py - adapter
class TxtTemplateAdapter:
    def get_template(self, source: str) -> str:
        with open(source, 'r', encoding='utf-8') as f:
            return f.read()