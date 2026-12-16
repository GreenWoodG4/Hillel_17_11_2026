import requests

response = requests.get('https://www.cardhorizon.com')
print(response.status_code)
print(response.content.decode("utf_8"))