from app.utils.java_client import call_java_api

async def generate_invoice(subscription_id: int, amount: float):
    # Using params as per Java Controller
    endpoint = f"/api/v1/invoices?subscriptionId={subscription_id}&amount={amount}"
    return await call_java_api(endpoint, method="POST")
