from langgraph.graph import StateGraph, END
from app.graph.state import WorkflowState
from app.llm.model import get_llm
from langchain_core.messages import HumanMessage
from app.graph.supervisor import supervisor_step

def plan_step(state: WorkflowState):
    llm = get_llm()
    prompt = f'Plan the steps to fulfill this request: {state[\'user_instruction\']}. Return a list of steps.'
    response = llm.invoke([HumanMessage(content=prompt)])
    # Simplified planning: split response into lines
    steps = [line.strip() for line in response.content.split('\n') if line.strip()]
    return {'plan': steps, 'status': 'PLANNED'}

def build_workflow():
    workflow = StateGraph(WorkflowState)

    workflow.add_node('planner', plan_step)
    workflow.add_node('supervisor', supervisor_step)
    
    workflow.set_entry_point('planner')
    workflow.add_edge('planner', 'supervisor')
    workflow.add_edge('supervisor', END)

    return workflow.compile()

# Initialize workflow
app_graph = build_workflow()