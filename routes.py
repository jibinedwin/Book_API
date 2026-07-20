from flask import jsonify, request
from models import Book
from database import db

def register_routes(app):
    
    @app.route("/books",methods=["GET"])
    def view_books():
        result=[]
        books=Book.query.all()
        for book in books:
            result.append({
                "id":book.id,
                "title":book.title,
                "author":book.author,
                "price":book.price
            })
        return jsonify(result)
    

    @app.route("/books",methods=["POST"])
    def add_book():
        data= request.get_json()

        if not data:
            return jsonify({
                "message" : "No data provided"
            })
        if "title" not in data:
            return jsonify({
                "message" : "Title is required"
            })
        if "author" not in data:
            return jsonify({
                "message" : "Author name is required"
            })
        if "price" not in data:
            return jsonify({
                "message" : "Price is required"
            })

        books=Book.query.all()

        for book in books:
            if book.title.lower()==data["title"].lower():
                return jsonify({
                    "message" : "Book title is already exist"
                })
        



        book=Book(
            title=data["title"],
            author=data["author"],
            price=data["price"]
        )

        db.session.add(book)
        db.session.commit()

        return jsonify({
            "message" : "Book is successfully added",
            "book" : {
                "id" : book.id,
                "title" : book.title,
                "author" : book.author,
                "price" : book.price
            }
        })
    

    @app.route("/books/<int:id>",methods=["GET"])
    def single_book(id):
        book=Book.query.get(id)

        if not book:
            return jsonify({
                "message" : "Book not found"
            })
        
        return jsonify({
            "id" : book.id,
            "title" : book.title,
            "author" : book.author,
            "price" : book.price
        })
    


    @app.route("/books/<int:id>",methods=["PUT"])
    def update_book(id):
        data=request.get_json()
        books=Book.query.all()

        for book in books:
            if id == book.id:
                book.title= data["title"]
                book.author = data["author"]
                book.price = data["price"]
                db.session.commit()

                return jsonify({
                    "message" : "Book details are updated"
                })
        return jsonify({
            "message" : "Book not found"
        })
    


    @app.route("/books/<int:id>",methods=["DELETE"])
    def delete_book(id):

        books=Book.query.all()

        for book in books:
            if id == book.id:
                db.session.delete(book)
                db.session.commit()
                return jsonify({
                    "message" : "Booke deleted successfully"
                })
        return jsonify({
            "message" : "Book not found"
        })