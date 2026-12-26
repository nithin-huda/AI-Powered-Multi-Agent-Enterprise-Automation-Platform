# System Architecture

This document describes the high-level architecture and technical design of the **AI-Powered Multi-Agent Enterprise Automation Platform**.

## 1. Architectural Overview

The system follows a **decoupled multi-service architecture**, separating core business governance from AI-driven orchestration.

### Core Components:

1.  **React Frontend:** A TypeScript-based SPA (Single Page Application) that provides the user interface for human operators.
2.  **Java Spring Boot (Enterprise Backend):** The "Brain of Record." It owns the database, handles authentication, executes business rules, and exposes **MCP (Model Context Protocol)** tools.
3.  **Python FastAPI (AI Engine):** The "Cognitive Engine." It runs the **LangGraph** multi-agent runtime, processes natural language, and coordinates the execution of complex workflows.
4.  **PostgreSQL:** The persistent relational store for all enterprise data.

---

## 2. Request Flow & Coordination

The following sequence diagram illustrates the flow of a natural language instruction:

```mermaid
sequenceDiagram
    participant U as User (React UI)
    participant J as Spring Boot (Java)
    participant A as FastAPI (AI Engine)
    participant L as LLM (OpenAI/Anthropic)
    participant DB as PostgreSQL

    U->>J: POST /api/v1/workflows/execute (User Instruction)
    J->>A: POST /orchestrate (Forward instruction + Context)
    
    rect rgb(230, 240, 255)
    Note over A,L: LangGraph Loop
    A->>L: What is the first step for this request?
    L-->>A: Step 1: registerCustomer(name="John")
    end

    A->>J: [MCP Call] registerCustomer(name="John")
    J->>DB: INSERT INTO customers ...
    DB-->>J: Customer ID: 101
    J-->>A: {status: "success", customerId: 101}

    rect rgb(230, 240, 255)
    A->>L: Step 1 complete. What next?
    L-->>A: Step 2: createSubscription(customerId: 101)
    end

    A-->>J: Workflow Paused (Needs Human Approval)
    J-->>U: SSE/WebSocket: "Approval Required for Customer 101"
    U->>J: POST /api/v1/approvals/approve
    J->>A: Resume Workflow (Approved)

    A->>J: [MCP Call] finalizeSubscription(101)
    J->>DB: UPDATE subscriptions ...
    J-->>A: {status: "active"}

    A-->>J: Workflow Complete
    J-->>U: Update UI: "Workflow Finished Successfully"
```

---

## 3. Communication Protocols

| Interface | Protocol | Description |
| :--- | :--- | :--- |
| **Frontend ↔ Backend** | REST (JSON) | Standard command/query operations. |
| **Frontend ↔ Backend** | SSE / WebSockets | Real-time notifications for workflow updates and human-in-the-loop approvals. |
| **Backend ↔ AI Engine** | REST (JSON) | Task orchestration and workflow triggering. |
| **AI Engine ↔ Backend** | **MCP (Model Context Protocol)** | Standardized way for AI agents to invoke approved backend tools. |
| **Backend ↔ DB** | JDBC (PostgreSQL) | Secure, transactional relational data access. |

---

## 4. Key Architectural Rules

1.  **Data Sovereignty:** Only Spring Boot connects to PostgreSQL. The AI Engine never has raw DB credentials.
2.  **Stateless AI Engine:** The AI engine should be stateless where possible; the workflow state is maintained by LangGraph and persisted periodically.
3.  **Governance via MCP:** Tools exposed to agents must be "coarse-grained" (e.g., `RegisterCustomer` rather than `ExecuteSQL`). Every tool call is authenticated and audited.
4.  **Environment Isolation:** All configuration (ports, secrets, DB URLs) is managed through Environment Variables.
5.  **Fail-Safe Operations:** All mutation operations (writes) should be idempotent or support clear error/rollback states.
