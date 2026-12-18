
# Book Management API

A simple Book Management REST API built using Python.

This project allows users to manage books using HTTP methods and JSON file storage.

## Features

- Get all books
- Get a single book by ID
- Search books by title
- Filter books by category
- Add a new book
- Update book information
- Delete a book
- Python client using Requests

## Technologies Used

- Python
- HTTP Server
- JSON
- Postman
- Python Requests
- Git and GitHub

## Project Structure

    Book-Management-API/
    |
    |-- server.py
    |-- client.py
    |-- database.json
    |-- README.md
    |-- .gitignore

## Installation

Clone the repository:

    git clone https://github.com/YOUR-USERNAME/Book-Management-API.git

Go to the project folder:

    cd Book-Management-API

Install Requests:

    pip install requests

## Run the Server

    python server.py

Server URL:

    http://127.0.0.1:5000

## Run the Client

Open another terminal and run:

    python client.py

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/books | Get all books |
| GET | /api/books/1 | Get one book |
| GET | /api/books?search=Python | Search books |
| GET | /api/books?category=Programming | Filter books |
| POST | /api/books | Add a book |
| PUT | /api/books/1 | Update a book |
| DELETE | /api/books/1 | Delete a book |

## Testing

API endpoints can be tested using Postman.

## Author

Arnab Biswas

## License

This project is created for educational purposes.
