import requests

url = "http://127.0.0.1:8000/api/student/"

data = {
    "name": "Prai",
    "age": 24,
    "course": "AI"
}

response = requests.post(url, json=data)

# print(response.status_code)
# print(response.json())

print("Status:", response.status_code)
print("Raw response:", response.text)