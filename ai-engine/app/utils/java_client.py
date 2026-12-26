import httpx
import os
from dotenv import load_dotenv

load_dotenv()

JAVA_BACKEND_URL = os.getenv("JAVA_BACKEND_URL", "http://localhost:8080")

async def call_java_api(endpoint: str, method: str = "GET", data: dict = None):
    url = f"{JAVA_BACKEND_URL}{endpoint}"
    async with httpx.AsyncClient() as client:
        if method == "POST":
            response = await client.post(url, json=data)
        else:
            response = await client.get(url)
        return response.json()
