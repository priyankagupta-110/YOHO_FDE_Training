from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# 1. Configure Engine with Connection Pooling & Echo Logging (Bonus Challenge)
# - pool_size=5: Keeps up to 5 database connections open and ready in the pool for reuse.
# - max_overflow=2: Allows up to 2 extra temporary connections during traffic spikes (max 7 total),
#   which close automatically once the spike ends.
# - echo=True: Prints every SQL statement SQLAlchemy executes behind the scenes.
engine = create_engine(
    "sqlite:///store.db",
    pool_size=5,
    max_overflow=2,
    echo=True
)

Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)


# 2. Define Customer and Order Models (One-to-Many Relationship)
class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    # One customer -> Many orders
    orders = relationship("Order", back_populates="customer")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    item = Column(String, nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"))

    # Many orders -> One customer
    customer = relationship("Customer", back_populates="orders")


# 3. Create Tables & Seed Data
def init_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


def seed_data():
    """Creates 3 customers with 2 orders each using session.add and session.commit."""
    session = SessionLocal()
    try:
        c1 = Customer(name="Arun", orders=[Order(item="Laptop"), Order(item="Mouse")])
        c2 = Customer(name="Priya", orders=[Order(item="Keyboard"), Order(item="Monitor")])
        c3 = Customer(name="Rahul", orders=[Order(item="Desk"), Order(item="Chair")])

        session.add(c1)
        session.add(c2)
        session.add(c3)
        session.commit()
    finally:
        session.close()


# 4. One Session Per Request Function (Open -> Use -> Close)
def handle_request(customer_name):
    """Opens a fresh session for a single request, runs queries, and closes it."""
    session = SessionLocal()
    try:
        # Query all orders of one customer using the relationship (no manual join)
        customer = session.query(Customer).filter_by(name=customer_name).first()
        print(f"\n--- Orders for {customer.name} ---")
        for order in customer.orders:
            print(f"- {order.item}")

        # Output showing all customers with their order counts
        print("\n--- Customers and Their Order Counts ---")
        customers = session.query(Customer).all()
        for c in customers:
            print(f"{c.name}: {len(c.orders)} orders")
    finally:
        session.close()


if __name__ == "__main__":
    init_db()
    seed_data()
    handle_request("Arun")
