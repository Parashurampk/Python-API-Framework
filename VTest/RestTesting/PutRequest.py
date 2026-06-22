import requests

headers = {
    "Accept": "text/plain",
    "Content-Type": "application/json"
}

request_payload = {
    "id": 150,
    "title": "Parashuram API testing - Updated",
    "dueDate": "2026-06-11T17:34:37.480Z",
    "completed": True
}

response = requests.put(
    "https://fakerestapi.azurewebsites.net/api/v1/Activities/150",
    headers=headers,
    json=request_payload
)

print("Status Code:", response.status_code)
print("Response Body:", response.text)

if response.status_code in [200, 204]:
    print("Record updated successfully")
else:
    print(f"Update failed: {response.status_code}")
    print(response.text)