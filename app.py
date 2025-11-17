from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase




# Base class for SQLAlchemy 
class Base(DeclarativeBase):
    pass

# Initialize Flask App + SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///shop.db"

db = SQLAlchemy(model_class=Base)
db.init_app(app)