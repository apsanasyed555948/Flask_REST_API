# Flask REST API Engine

## Project Overview
A lightweight RESTful API server built using Python and Flask. It supports GET and POST requests and handles raw JSON payloads.

## Features
- GET API to retrieve data.
- POST API to submit JSON data.
- Retrieve all users.
- Retrieve individual users by ID.
- JSON response handling.
- Input validation and error handling.

## Technologies Used
- Python 3
- Flask
- REST API
- JSON

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| POST | /users | Add a user |
| GET | /users | Retrieve all users |
| GET | /users/1 | Retrieve user by ID |

## How to Run

1. Install Flask:

```bash
py -m pip install flask
```

2. Run the application:

```bash
py app.py
```

3. Open `http://127.0.0.1:5000` in your browser.

4. Use Postman to test GET and POST requests.

## Author
Afsana

## Conclusion
This project demonstrates how to build and test RESTful APIs using Flask, HTTP methods, and JSON data.
