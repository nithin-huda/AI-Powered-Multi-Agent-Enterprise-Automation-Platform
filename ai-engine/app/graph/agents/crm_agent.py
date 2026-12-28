from app.utils.java_client import call_java_api

async def register_customer(name: str, email: str):
    data = {"name": name, "email": email}
    return await call_java_api("/api/v1/customers", method="POST", data=data)
