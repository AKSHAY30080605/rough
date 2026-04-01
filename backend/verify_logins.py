import requests

url = "http://127.0.0.1:8000/api/v1/auth/login"
credentials = [
    ("donor@test.com", "test123"),
    ("ngo@test.com", "test123"),
    ("volunteer@test.com", "test123"),
    ("savithaks@gmail.com", "Akshay@20058")
]

for email, password in credentials:
    res = requests.post(url, data={"username": email, "password": password})
    print(f"Login for {email}: {res.status_code}")
