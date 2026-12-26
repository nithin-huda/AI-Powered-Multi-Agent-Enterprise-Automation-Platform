# Database Design

This document outlines the initial relational database schema for the **AI-Powered Multi-Agent Enterprise Automation Platform**, designed for PostgreSQL.

## 1. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    CUSTOMER ||--o{ SUBSCRIPTION : "has"
    SUBSCRIPTION ||--o{ INVOICE : "generates"
    CUSTOMER {
        bigint id PK
        string name
        string email
        timestamp created_at
    }
    SUBSCRIPTION {
        bigint id PK
        bigint customer_id FK
        string plan_type
        string status
        timestamp start_date
    }
    INVOICE {
        bigint id PK
        bigint subscription_id FK
        decimal amount
        string status
        timestamp created_at
    }
```

## 2. Table Specifications

### `customers`
- **Purpose:** Stores core customer information.
- **Fields:**
    - `id`: BIGINT (Primary Key, Auto-increment)
    - `name`: VARCHAR(255)
    - `email`: VARCHAR(255)
    - `created_at`: TIMESTAMP

### `subscriptions`
- **Purpose:** Tracks active/pending customer service subscriptions.
- **Fields:**
    - `id`: BIGINT (Primary Key, Auto-increment)
    - `customer_id`: BIGINT (Foreign Key references customers.id)
    - `plan_type`: VARCHAR(50) (e.g., 'MONTHLY', 'YEARLY')
    - `status`: VARCHAR(20) (e.g., 'PENDING', 'ACTIVE', 'CANCELLED')
    - `start_date`: TIMESTAMP

### `invoices`
- **Purpose:** Records billing generated from subscriptions.
- **Fields:**
    - `id`: BIGINT (Primary Key, Auto-increment)
    - `subscription_id`: BIGINT (Foreign Key references subscriptions.id)
    - `amount`: DECIMAL(10, 2)
    - `status`: VARCHAR(20) (e.g., 'DRAFT', 'ISSUED', 'PAID')
    - `created_at`: TIMESTAMP

## 3. Database Strategy
- **ACID Compliance:** Rely on PostgreSQL's strict transactional integrity.
- **Migrations:** All schema changes must be managed via versioned SQL migration scripts in the `database/` folder (e.g., `V1__initial_schema.sql`).
- **Data Access:** No raw SQL in application code; use JPA/Hibernate entities in Java Spring Boot.
