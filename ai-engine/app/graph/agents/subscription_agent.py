from app.utils.java_client import call_java_api

async def create_subscription(customer_id: int, plan_type: str):
    # Using params as per Java Controller
    endpoint = f"/api/v1/subscriptions?customerId={customer_id}&planType={plan_type}"
    return await call_java_api(endpoint, method="POST")
