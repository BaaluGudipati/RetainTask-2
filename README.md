A lightweight and secure **URL shortening service** similar to bit.ly or TinyURL.
Built with **Python Flask**, fully in-memory storage, and designed to meet assignment requirements with clean architecture and reliable functionality.

---

##  Features
-  **Shorten long URLs** with a simple POST API.
-  **Redirect short codes** to the original URL.
-  **Analytics endpoint** to track click counts and creation time.
-  **URL validation & secure short-code generation**.
-  **Thread-safe in-memory storage**.
-  Full test suite using **pytest**.

---

##  Project Structure
```
url-shortener/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   └── utils.py
├── tests/
│   └── test_url_shortener.py
├── requirements.txt
└── README.md
```

---

##  Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup & Run
```bash
pip install -r requirements.txt
python -m flask --app app.main run


```
API will be available at: **http://localhost:5000**

### Running Tests
```bash
python -m pytest

```

---

##  API Endpoints

| Method | Endpoint                   | Description                       |
|--------|----------------------------|-----------------------------------|
| GET    | `/`                        | Health Check                      |
| POST   | `/api/shorten`             | Shorten a long URL                |
| GET    | `/<short_code>`            | Redirect to the original URL      |
| GET    | `/api/stats/<short_code>`  | Get click count and analytics     |

---

##  Notes
- In-memory store is used intentionally as per assignment guidelines.
- Code is organized for easy scalability if persistent storage is added later.
- Focus was on **clean API design, correctness, and minimal overengineering**.

---