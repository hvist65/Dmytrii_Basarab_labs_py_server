import requests
from requests.auth import HTTPBasicAuth

class NetworkHelper:
        def __init__(self, base_url, username=None, password=None):
            self.base_url = base_url.rstrip("/") + "/"
            self.auth = HTTPBasicAuth(username, password) if username and password else None

        def get(self,endpoint):
            url = f"{self.base_url}/api/{endpoint}/"
            response = requests.get(url,auth = self.auth)
            return response.status_code,response.json()

        def delete(self,endpoint,id):
            url = f"{self.base_url}/api/{endpoint}/{id}/"
            response = requests.delete(url,auth = self.auth)
            return response.status_code

#api = NetworkHelper(base_url="http://127.0.0.1:8001/", username = "admin", password = "12345")

#print(api.delete("couriers",1))