from app.graph.state import WorkflowState
from app.graph.agents.crm_agent import register_customer
from app.graph.agents.subscription_agent import create_subscription
from app.graph.agents.billing_agent import generate_invoice
from app.graph.agents.notification_agent import send_notification

async def supervisor_step(state: WorkflowState):
    plan = state.get("plan", [])
    results = []
    
    # Simple execution loop based on plan
    for step in plan:
        # This is a highly simplified execution logic for MVP
        if "register" in step.lower():
            # In a real scenario, extract data from instruction/plan
            res = await register_customer("John", "john@example.com")
            results.append({"step": step, "result": res})
            
        elif "subscription" in step.lower():
            # Assuming previous step gave customer_id
            customer_id = results[-1]["result"]["id"]
            res = await create_subscription(customer_id, "MONTHLY")
            results.append({"step": step, "result": res})
            
        elif "invoice" in step.lower():
            subscription_id = results[-1]["result"]["id"]
            res = await generate_invoice(subscription_id, 99.00)
            results.append({"step": step, "result": res})
            
        elif "notify" in step.lower():
            res = await send_notification("Workflow completed successfully")
            results.append({"step": step, "result": res})
            
    return {"results": results, "status": "FINISHED"}
