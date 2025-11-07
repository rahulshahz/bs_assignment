import requests
from config.config import RAPIDAPI_KEY

def translate_to_english(text):
    if RAPIDAPI_KEY:
        try:
            headers = {
                "X-RapidAPI-Key": RAPIDAPI_KEY,
                "X-RapidAPI-Host": "rapid-translate-multi-traduction.p.rapidapi.com",
                "Content-Type": "application/json"
            }
            payload = {
                "from": "es",
                "to": "en", 
                "q": text
            }
            response = requests.post(
                "https://rapid-translate-multi-traduction.p.rapidapi.com/t",
                headers=headers,
                json=payload,
                timeout=5
            )
            response.raise_for_status()
            result = response.json()

            if isinstance(result, list) and len(result) > 0:
                return result[0]
        except:
            pass

    try:
        from googletrans import Translator
        return Translator().translate(text, src='es', dest='en').text
    except:
        return text