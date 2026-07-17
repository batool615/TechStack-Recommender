
import re
def clean_text(text:str)->str:
    text=text.lower()
    text=re.sub(r"[^a-z ]"," ",text)
    return " ".join(dict.fromkeys(text.split()))
