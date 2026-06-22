import requests

header = {
    "Accept": "text/plain",
    "Content-Type": "application/json"
}

request_payload = {
    "id": 150,
    "title": "Parashuram API testing",
    "dueDate": "2026-06-11T17:34:37.480Z",
    "completed": True
}

response = requests.post(
    "https://fakerestapi.azurewebsites.net/api/v1/Activities",
    headers=header,
    json=request_payload
)

print(response.status_code)
print(response.json())

data= response.json()

print(data['id'])
print(data['title'])
print(data['dueDate'])
print(data['completed'])

assert response.status_code == 200
assert data['id'] ==150
assert data['title'] == "Parashuram API testing"
assert data ['dueDate'] == "2026-06-11T17:34:37.48Z"




'''
if response.status_code == 200:
    print("Activity created successfully")
else:
    print(f"Failed: {response.status_code}")
    print(response.text)
'''