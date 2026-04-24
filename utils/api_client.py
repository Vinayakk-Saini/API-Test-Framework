import requests
from utils.config import BASE_URL, TIMEOUT


class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        return self.session.request("GET", url, timeout=TIMEOUT)
