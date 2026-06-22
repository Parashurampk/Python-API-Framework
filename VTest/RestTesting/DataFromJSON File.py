import json

import requests

header = {
    "Accept": "text/plain",
    "Content-Type": "application/json"
}

json_file = open('./users.json')
json_payload = json.load(json_file)

response = requests.post(
    "https://fakerestapi.azurewebsites.net/api/v1/Activities",
    headers=header,
    json=json_payload
)

print(response.status_code)
print(response.json())

d