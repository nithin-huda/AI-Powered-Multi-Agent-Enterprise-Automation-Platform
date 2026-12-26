# Business Workflow Specification

This document details the primary business workflow for the **AI-Powered Multi-Agent Enterprise Automation Platform**.

## 1. Workflow: Customer Onboarding & Billing
**Goal:** Register a new customer, activate a subscription, and issue the first invoice.

### Steps:
1.  **Request Input:** User enters natural language request (e.g., *"Register customer John, create monthly subscription, generate invoice"*).
2.  **Intent Parsing (AI):** The AI engine parses the request to extract entities:
    - `Action`: Register Customer
    - `Name`: John
    - `Action`: Create Subscription
    - `Plan`: MONTHLY
    - `Action`: Generate Invoice
3.  **Customer Registration (MCP Tool):**
    - Agent calls `registerCustomer(name="John")`.
    - Backend validates input, checks for existing customer, saves to DB, returns `customer_id`.
4.  **Subscription Drafting (MCP Tool):**
    - Agent calls `draftSubscription(customer_id=101, plan="MONTHLY")`.
    - Backend creates subscription with status `PENDING_APPROVAL`.
5.  **Human Approval Gate:**
    - Workflow pauses.
    - System notifies Operator via UI.
    - Operator clicks "Approve".
6.  **Subscription Activation (Backend):**
    - Backend updates subscription status to `ACTIVE`.
7.  **Invoice Generation (MCP Tool):**
    - Agent calls `generateInvoice(subscription_id=501)`.
    - Backend generates invoice and returns `invoice_number`.
8.  **Completion & Notification:**
    - System updates UI workflow status to "Finished".
    - Final confirmation message sent to Operator.

## 2. Handling Failures
- **Validation Errors:** If input is incomplete (e.g., missing customer name), the agent prompts the user to provide it.
- **Backend Errors:** If a tool call fails (e.g., database connection error), the agent reports the failure to the user and halts the workflow gracefully.
- **Approval Rejection:** If the operator rejects the subscription, the workflow terminates and notifies the user.
