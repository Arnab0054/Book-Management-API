
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

DATABASE_FILE = "database.json"


# Load database
def load_database():
    with open(DATABASE_FILE, "r") as file:
        return json.load(file)


# Save database
def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


class BookAPI(BaseHTTPRequestHandler):

    # Send JSON response
    def send_json(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps(data).encode("utf-8")
        )

    # Read request body
    def read_json_body(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        try:
            return json.loads(body.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return None

    # GET API
    def do_GET(self):

        parsed_url = urlparse(self.path)
        path = parsed_url.path
        params = parse_qs(parsed_url.query)

        db = load_database()
        books = db["books"]

        # Get all books
        if path == "/api/books":

            # Search by title
            search = params.get("search", [""])[0].lower()

            # Filter by category
            category = params.get("category", [""])[0].lower()

            result = books

            if search:
                result = [
                    book for book in result
                    if search in book["title"].lower()
                ]

            if category:
                result = [
                    book for book in result
                    if category == book["category"].lower()
                ]

            self.send_json(200, {
                "message": "Books found",
                "data": result
            })

        # Get one book
        elif path.startswith("/api/books/"):

            try:
                book_id = int(path.split("/")[-1])
            except ValueError:
                self.send_json(400, {
                    "message": "Invalid book ID"
                })
                return

            book = next(
                (b for b in books if b["id"] == book_id),
                None
            )

            if book:
                self.send_json(200, {
                    "message": "Book found",
                    "data": book
                })
            else:
                self.send_json(404, {
                    "message": "Book not found"
                })

        else:
            self.send_json(404, {
                "message": "Endpoint not found"
            })

    # POST API
    def do_POST(self):

        if self.path != "/api/books":
            self.send_json(404, {
                "message": "Endpoint not found"
            })
            return

        data = self.read_json_body()

        if not isinstance(data, dict):
            self.send_json(400, {
                "message": "Invalid JSON body"
            })
            return

        required_fields = [
            "title", "author", "category", "price"
        ]

        if not all(field in data for field in required_fields):
            self.send_json(400, {
                "message": "All fields are required"
            })
            return

        db = load_database()
        books = db["books"]

        new_book = {
            "id": max(
                (book["id"] for book in books),
                default=0
            ) + 1,
            "title": data["title"],
            "author": data["author"],
            "category": data["category"],
            "price": data["price"]
        }

        books.append(new_book)
        save_database(db)

        self.send_json(201, {
            "message": "Book added successfully",
            "data": new_book
        })

    # PUT API
    def do_PUT(self):

        path = urlparse(self.path).path

        try:
            book_id = int(path.split("/")[-1])
        except ValueError:
            self.send_json(400, {
                "message": "Invalid book ID"
            })
            return

        data = self.read_json_body()

        if not isinstance(data, dict):
            self.send_json(400, {
                "message": "Invalid JSON body"
            })
            return

        db = load_database()
        books = db["books"]

        book = next(
            (b for b in books if b["id"] == book_id),
            None
        )

        if not book:
            self.send_json(404, {
                "message": "Book not found"
            })
            return

        required_fields = [
            "title", "author", "category", "price"
        ]

        if not all(field in data for field in required_fields):
            self.send_json(400, {
                "message": "All fields are required"
            })
            return

        book["title"] = data["title"]
        book["author"] = data["author"]
        book["category"] = data["category"]
        book["price"] = data["price"]

        save_database(db)

        self.send_json(200, {
            "message": "Book updated successfully",
            "data": book
        })

    # DELETE API
    def do_DELETE(self):

        path = urlparse(self.path).path

        try:
            book_id = int(path.split("/")[-1])
        except ValueError:
            self.send_json(400, {
                "message": "Invalid book ID"
            })
            return

        db = load_database()
        books = db["books"]

        book = next(
            (b for b in books if b["id"] == book_id),
            None
        )

        if not book:
            self.send_json(404, {
                "message": "Book not found"
            })
            return

        db["books"] = [
            b for b in books if b["id"] != book_id
        ]

        save_database(db)

        self.send_json(200, {
            "message": "Book deleted successfully"
        })


# Start server
server = HTTPServer(("127.0.0.1", 5000), BookAPI)

print("Book Management API running...")
print("URL: http://127.0.0.1:5000")

server.serve_forever()
