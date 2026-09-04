# FastAPI & React Practice Project

A full-stack practice project built to gain hands-on experience connecting a **Python backend with a React frontend**. The project serves as a learning environment for understanding REST APIs, database operations with SQLAlchemy, and full-stack application structure.

## Tech Stack

* **Backend:** Python, FastAPI, SQLAlchemy ORM
* **Database:** PostgreSQL
* **Frontend:** React, HTML, CSS
* **Tools:** Git, GitHub, Uvicorn

## Features

* FastAPI backend with REST API routes
* PostgreSQL database integration
* SQLAlchemy ORM for database operations
* Pydantic models for request and response validation
* React frontend for interacting with the backend
* Interactive API documentation using Swagger UI

## Project Structure

```text
fastapi-learning/
├── frontend/             # React frontend code
├── main.py               # Main FastAPI application and API routes
├── database.py           # PostgreSQL connection setup
├── database_model.py     # SQLAlchemy ORM models
├── models.py             # Pydantic schemas for data validation
├── check_db.py           # Script to test database connectivity
├── .gitignore
└── README.md
```

## How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/jagtapnilesh038-hash/fastapi-learning.git
cd fastapi-learning
```

### 2. Set Up the Python Environment

Create and activate a virtual environment:

```bash
python -m venv myenv
```

On Windows:

```bash
myenv\Scripts\activate
```

### 3. Install Backend Dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary
```

### 4. Configure PostgreSQL

1. Make sure PostgreSQL is installed and running.
2. Create a database for the project.
3. Update the database connection settings in `database.py` with your local PostgreSQL configuration.

> **Important:** Never commit database passwords, API keys, or other sensitive credentials to GitHub.

### 5. Start the Backend

```bash
uvicorn main:app --reload
```

The backend will be available at:

**API:** `http://127.0.0.1:8000`

**Swagger UI:** `http://127.0.0.1:8000/docs`

### 6. Start the Frontend

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
npm install
npm run dev
```

> The frontend commands may vary depending on the React setup used in the project.

## Learning Outcomes

Through this project, I gained practical experience with:

* Building REST APIs using FastAPI
* Connecting Python applications with PostgreSQL
* Working with SQLAlchemy ORM
* Implementing data validation with Pydantic
* Connecting a React frontend with a Python backend
* Using Git and GitHub for version control
* Understanding the structure of a full-stack application

## Future Improvements

* [ ] Add JWT-based authentication and user login
* [ ] Expand and improve CRUD functionality
* [ ] Improve the React UI and responsiveness
* [ ] Add unit and integration tests
* [ ] Improve error handling and API validation
* [ ] Deploy the application to a cloud platform

## Author

**Nilesh Jagtap**

BE Artificial Intelligence & Machine Learning
PES Modern College of Engineering, Pune
