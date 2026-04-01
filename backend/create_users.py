import requests
import json

base_url = "http://localhost:8000/api/v1/auth/register"
users = [
    {"email":"donor@test.com","full_name":"Test Donor","role":"DONOR","password":"test123"},
    {"email":"ngo@test.com","full_name":"Test NGO","role":"NGO","password":"test123"},
    {"email":"volunteer@test.com","full_name":"Test Volunteer","role":"VOLUNTEER","password":"test123"}
]

for u in users:
    try:
        res = requests.post(base_url, json=u)
        print(f"[{u['role']}] {u['email']} -> Status: {res.status_code} | Body: {res.text}")
    except Exception as e:
        print(f"[{u['role']}] {u['email']} -> Error: {e}")
