from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Float, Date, ForeignKey 



# Base class for SQLAlchemy 
class Base(DeclarativeBase):
    pass

# Initialize Flask App + SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///shop.db"

db = SQLAlchemy(model_class=Base)
db.init_app(app)

# Customer Table 

class Customers(db.Model):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String, unique=True)
    phone: Mapped[str] = mapped_column(String)
    address: Mapped[str] = mapped_column(String)

    # Relationships
    service_tickets: Mapped[list["ServiceTickets"]] = relationship(
        back_populates="customer"
    )

#  Service Tickets Table

class ServiceTickets(db.Model):
    __tablename__ = "service_tickets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customers.id"), nullable=False
    )
    service_desc: Mapped[str] = mapped_column(String)
    service_date: Mapped[str] = mapped_column(Date)
    vin: Mapped[str] = mapped_column(String)

    # Relationships
    customer: Mapped["Customers"] = relationship(back_populates="service_tickets")
    mechanics: Mapped[list["Mechanics"]] = relationship(
        secondary="service_assignments", back_populates="service_tickets"
    )

#  Mechanic Table 

class Mechanics(db.Model):
    __tablename__ = "mechanics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String, unique=True)
    salary: Mapped[float] = mapped_column(Float)
    address: Mapped[str] = mapped_column(String)

    # Relationships
    service_tickets: Mapped[list["ServiceTickets"]] = relationship(
        secondary="service_assignments", back_populates="mechanics"
    )

#  Service Assignments Junction Table

class ServiceAssignments(db.Model):
    __tablename__ = "service_assignments"

    service_ticket_id: Mapped[int] = mapped_column(
        ForeignKey("service_tickets.id"), primary_key=True
    )
    mechanic_id: Mapped[int] = mapped_column(
        ForeignKey("mechanics.id"), primary_key=True
    )

#  Create tables 
with app.app_context():
    db.create_all()
    print("Database created (or already exists).")

if __name__ == "__main__":
    app.run(debug=True)
