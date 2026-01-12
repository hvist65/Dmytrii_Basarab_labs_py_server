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

#api = NetworkHelper(base_url="localhost", username = "admin", password = "admin")

#print(api.delete("couriers",1)

#response = requests.get(
#    "http://localhost:80/jsonapi/",
#    auth=HTTPBasicAuth("admin", "admin"),
#    verify=False  
#)
#print(response.status_code, response.json())

