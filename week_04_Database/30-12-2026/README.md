# Week 04 — Database Engineering (30-12-2026)

This repository contains the complete solutions, scripts, migration histories, and execution outputs for **SQL Transactions, SQLAlchemy ORM & Pooling, Alembic Migrations, MongoDB Aggregations, and PostgreSQL `pgvector`**.

---

## Folder Structure

```text
30-12-2026/
├── task_01/
│   └── task1_transfer.py          # Atomic bank transfer transaction & rollback tests
├── task_02/
│   └── models.py                  # SQLAlchemy ORM models, connection pooling & session management
├── task_03/
│   ├── .env                       # Environment configuration (DATABASE_URL)
│   ├── alembic.ini                # Alembic configuration
│   ├── alembic_models.py          # SQLAlchemy Customer model for schema migrations
│   └── alembic/                   # Migration environment & version history scripts
├── task_04/
│   ├── mongo_tasks.py             # MongoDB CRUD, aggregation ($match/$group), and $lookup
│   ├── pgvector_task.sql          # PostgreSQL vector(3) similarity search (<->)
│   ├── mongodb_output.png         # Screenshot of MongoDB execution output
│   └── pgvector_output.png        # Screenshot of pgvector similarity search output
└── README.md
```

---

## Task 1: SQL Transactions (`task_01/task1_transfer.py`)

Implemented an atomic `transfer(from_id, to_id, amount)` function wrapped in a transaction block (`with engine.begin() as conn:`) to guarantee all-or-nothing execution across debit and credit operations.

### Verified Output
```text
After transfer: Arun 8000, Priya 7000
Simulated failure -> rolled back: Arun 8000, Priya 7000
Insufficient balance -> Transfer rejected
```

---

## Task 2: SQLAlchemy ORM & Connection Pooling (`task_02/models.py`)

* **Models & Relationships:** Defined `Customer` and `Order` ORM models linked via a one-to-many `relationship()` and `ForeignKey`.
* **Session Management:** Used a one-session-per-request pattern (`open -> query -> close`) instead of a persistent global session.
* **Connection Pooling Explanation:**
  * `pool_size=5`: Maintains up to **5 persistent database connections** open in the pool for immediate reuse across requests.
  * `max_overflow=2`: Allows up to **2 temporary extra connections** during sudden traffic spikes (up to 7 total connections), closing them automatically once demand drops.

### Verified Output
```text
--- Orders for Arun ---
- Laptop
- Mouse

--- Customers and Their Order Counts ---
Arun: 2 orders
Priya: 2 orders
Rahul: 2 orders
```

### Bonus Challenge: Generated Lazy-Load SQL (`echo=True`)
When accessing `customer.orders`, SQLAlchemy automatically executes:
```sql
SELECT orders.id, orders.item, orders.customer_id 
FROM orders 
WHERE ? = orders.customer_id
```

---

## Task 3: Alembic Migrations (`task_03/`)

Configured Alembic to read `DATABASE_URL` from `.env`, auto-generated initial schema creation (`create customers`), added a `phone` column (`add phone`), rolled back one revision (`alembic downgrade -1`), and verified the column removal.

### Migration History (`alembic history`)
```text
4b6c0ddb6589 -> 4c4718e2b815 (head), add phone
<base> -> 4b6c0ddb6589, create customers
```

---

## Task 4: MongoDB & pgvector (`task_04/`)

### 1. MongoDB CRUD, Aggregation & `$lookup` (`mongo_tasks.py`)
* Inserted 5 employee records (`insert_many`), queried by department (`find`), and updated salary (`update_one`).
* Computed average salary per department (`$match` + `$group`) and joined `employees` with `departments` (`$lookup`).

### 2. PostgreSQL Vector Similarity Search (`pgvector_task.sql`)
* Enabled `CREATE EXTENSION IF NOT EXISTS vector;`, created a `vector(3)` table, inserted 4 embeddings, and retrieved the nearest neighbor to `[1, 2, 3]` using the Euclidean distance operator (`<->`), returning **`Item A`** with **`distance = 0`**.

### Bonus Challenge: MongoDB vs. PostgreSQL for an HR System
1. Choose **PostgreSQL** for structured HR records like employee profiles, payroll, tax deductions, and attendance where strict data accuracy and ACID transactions are essential.
2. PostgreSQL enforces clear schemas and foreign keys, preventing orphan records across departments and salaries.
3. Choose **MongoDB** for unstructured or rapidly changing HR data, such as parsed resumes, interview notes, and custom performance review forms.
4. MongoDB’s flexible JSON-like documents allow different teams to store varying candidate attributes without altering table schemas.
5. Together, PostgreSQL serves as the reliable core system of record while MongoDB handles flexible candidate pipelines and document storage.
