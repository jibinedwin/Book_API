from flask import Flask
from config import Config
from database import db
from models import Book
from routes import register_routes

app=Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

register_routes(app)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "Book API is Running..."

if __name__ == "__main__":
    app.run(debug=True)