import os
import requests

def save_image(url, path):
    try:

        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        with open(path, "wb") as f:
            f.write(response.content)
        return True
    except:
        return False