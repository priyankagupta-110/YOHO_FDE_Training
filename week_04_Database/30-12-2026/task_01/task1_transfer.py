from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///bank.db")

def setup_database():
    with engine.begin() as conn:
        conn.execute(text("DROP TABLE IF EXISTS accounts"))
        conn.execute(text("""
            CREATE TABLE accounts (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                balance INTEGER NOT NULL
            )
        """))
        conn.execute(text("""
            INSERT INTO accounts (id, name, balance) VALUES 
            (1, 'Arun', 10000),
            (2, 'Priya', 5000)
        """))

def get_balances():
    with engine.connect() as conn:
        rows = conn.execute(
            text("SELECT name, balance FROM accounts ORDER BY id")
        ).fetchall()
        return f"{rows[0][0]} {rows[0][1]}, {rows[1][0]} {rows[1][1]}"

def transfer(from_id, to_id, amount, simulate_error=False):
    with engine.begin() as conn:
        sender = conn.execute(
            text("SELECT balance FROM accounts WHERE id = :id"),
            {"id": from_id}
        ).fetchone()

        if not sender or sender[0] < amount:
            raise ValueError("Insufficient balance")

        conn.execute(
            text("UPDATE accounts SET balance = balance - :amt WHERE id = :id"),
            {"amt": amount, "id": from_id}
        )

        if simulate_error:
            raise RuntimeError("Forced failure after debit!")

        conn.execute(
            text("UPDATE accounts SET balance = balance + :amt WHERE id = :id"),
            {"amt": amount, "id": to_id}
        )

if __name__ == "__main__":
    setup_database()

    transfer(1, 2, 2000)
    print(f"After transfer: {get_balances()}")

    try:
        transfer(1, 2, 1000, simulate_error=True)
    except RuntimeError:
        print(f"Simulated failure -> rolled back: {get_balances()}")

    try:
        transfer(1, 2, 50000)
    except ValueError:
        print("Insufficient balance -> Transfer rejected")
