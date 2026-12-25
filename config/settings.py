import os

BASE_URL = os.getenv("BASE_URL", "https://practicesoftwaretesting.com")
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "15"))
