from app.graph.state import WorkflowState
from app.graph.agents.crm_agent import register_customer
from app.graph.agents.subscription_agent import create_subscription
from app.graph.agents.billing_agent import generate_invoice
from app.graph.agents.notification_agent import send_notification

async def supervisor_step(state: WorkflowState):
    plan = state.get("plan", [])
    results = []
    
    # 1. Register Customer
    res_crm = await register_customer("John", "john@example.com")
    results.append({"step": "Register", "result": res_crm})
    
    # 2. Create Subscription
    customer_id = res_crm["id"]
    res_sub = await create_subscription(customer_id, "MONTHLY")
    results.append({"step": "Subscription", "result": res_sub})
    
    # 3. Human Approval (Simulated)
    print(f"WAITING FOR HUMAN APPROVAL for Subscription {res_sub['id']}")
    
    # 4. Generate Invoice
    subscription_id = res_sub["id"]
    res_inv = await generate_invoice(subscription_id, 99.00)
    results.append({"step": "Invoice", "result": res_inv})
    
    # 5. Notify
    res_not = await send_notification("Workflow completed successfully")
    results.append({"step": "Notify", "result": res_not})
            
    return {"results": results, "status": "FINISHED"}
