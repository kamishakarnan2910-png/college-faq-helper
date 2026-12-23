
import os
import sys
import requests
from dotenv import load_dotenv, find_dotenv

env_path = find_dotenv(usecwd=True)
load_dotenv(env_path, override=True)

key = os.getenv("GEMINI_API_KEY")

print("Environment file:", env_path)
print("API key found:", bool(key))

if not key:
    sys.exit("No Key found. Check your .env file.")

reply = requests.post(
    "https://generativelanguage.googleapis.com/v1beta/interactions",
    headers={"x-goog-api-key": key},
    json={
        "model": os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        "input": "Explain what an API is to a college student in two sentences.",
        "store": False,
    },
    timeout=30,
)

print("Status:", reply.status_code)

if reply.status_code != 200:
    sys.exit(reply.text)

for step in reply.json().get("steps", []):
    if step.get("type") == "model_output":
        for item in step.get("content", []):
            if item.get("type") == "text":
                print(item.get("text"))
