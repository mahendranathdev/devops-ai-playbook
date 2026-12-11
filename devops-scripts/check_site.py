import requests

url ="https://github.com"
response =  requests.get(url,timeout=5)
print(f"{url} -----> status{response.status_code}")
