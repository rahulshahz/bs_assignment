import os

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

BROWSERSTACK_USERNAME = os.getenv("BROWSERSTACK_USERNAME")
BROWSERSTACK_ACCESS_KEY = os.getenv("BROWSERSTACK_ACCESS_KEY")
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")

ELPAIS_OPINION_URL = "https://elpais.com/opinion/"

CAPABILITIES = [
    {
        "browserName": "Chrome",
        "os": "Windows", 
        "osVersion": "11",
        "sessionName": "Win-Chrome",
        "buildName": "ElPais Test"
    },
    {
        "browserName": "Chrome",
        "deviceName": "Google Pixel 7",
        "osVersion": "13.0",
        "realMobile": "true",
        "sessionName": "Pixel Test",
        "buildName": "ElPais Test"
    },
    {
        "browserName": "Edge",
        "os": "Windows",
        "osVersion": "10", 
        "sessionName": "Edge-Win",
        "buildName": "ElPais Test"
    },
    {
        "browserName": "Firefox",
        "os": "OS X",
        "osVersion": "Monterey",
        "sessionName": "Mac-Firefox", 
        "buildName": "ElPais Test"
    },
    {
        "browserName": "Chrome",
        "deviceName": "Samsung Galaxy S23",
        "osVersion": "13.0",
        "realMobile": "true",
        "sessionName": "Android Test",
        "buildName": "ElPais Test"
    }
]