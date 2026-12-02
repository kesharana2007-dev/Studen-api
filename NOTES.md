AIML Task 1: Student Records API

UNDERSTANDING THE PROJECT

1. What is a Backend?

The backend is the part of an application that users cannot directly see.

It receives requests, processes information, communicates with the database and sends responses.

What does a backend do?

1. Receives requests from applications.
2. Checks whether the data is valid.
3. Saves information in a database.
4. Fetches information from a database.
5. Updates and deletes information.
6. Sends responses to the client.

2. Why Do We Learn Backend Before AI?

1. AI models need an application or API to make them usable.
2. Backend knowledge helps us manage data.
3. APIs allow applications to communicate.
4. Databases store information required by AI systems.
5. Backend knowledge helps us build complete AI applications.

3. Project Description

The Student Records API manages student information.

It supports five main operations:

- Add a student.
- View all students.
- View one student by ID.
- Update student information.
- Delete a student.

________________________________ Environment Setup_________________________________________



Software Used

- Python 3.14 : A programming language used to develop applications.
- pydantic : validets data
- Visual Studio Code : code editor
- FastAPI : A Python framework used to create APIs.
- Uvicorn : A server used to run FastAPI applications.
- SQLAlchemy : A Python library used to work with databases.
- SQLite : stores student information
- Git : Tracks code changes
- GitHub : stores project code online
- postman : Tests API requests


STEP 1: Create the Project Folder

I created a project folder named:

"student-api"

Project location:

"C:\Users\Kesha\student-api"

Open the project in VS Code

1. Open VS Code.
2. Click File.
3. Select Open Folder.
4. Select the "student-api" folder.
5. Open the folder.

Open the VS Code terminal

1. Click Terminal.
2. Select New Terminal.
3. Make sure the terminal is opened inside the "student-api" folder.

STEP 2: Check Python

Check the installed Python version:

python --version

My installed Python version was:

"Python 3.14.3"

STEP 3: Create a Virtual Environment

What is a virtual environment?

A virtual environment creates a separate environment for installing packages for one project.

Command:

python -m venv venv

This creates a folder named "venv".

Activate the virtual environment

For Windows PowerShell:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force

Then run:

.\venv\Scripts\Activate.ps1

When it is activated, the terminal displays "(venv)".

Example:

(venv) PS C:\Users\Kesha\student-api>

Why do we activate it?

We activate it so the project uses its own installed Python packages.

STEP 4: Install Required Packages

Run:

pip install fastapi uvicorn sqlalchemy email-validator

What is each package used for?

- "fastapi" – Creates the API.
- "uvicorn" – Runs the API server.
- "sqlalchemy" – Works with the database.
- "email-validator" – Supports Pydantic EmailStr validation.

Check installed packages:

pip list

STEP 5: Create the Project Files

Create these files inside "student-api":

student-api/
│
├── venv/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── requirements.txt
├── .gitignore
├── README.md
└── NOTES.md

Purpose of each file

File| Purpose
main.py| Creates the FastAPI application and routes
database.py| Creates the database connection
models.py| Defines database tables
schemas.py| Validates input and output data
crud.py| Contains database operations
requirements.txt| Stores required packages
.gitignore| Tells Git which files to ignore
README.md| Explains the project
NOTES.md| Stores my learning notes


 UNDERSTANDING HOW THE WEB WORKS

1. What is an API?

API stands for Application Programming Interface.

It allows two software applications to communicate with each other.

2. Client and Server

- Client: Sends a request.
- Server: Receives and processes the request.
- Response: The result sent back by the server.

3. HTTP Methods

Method| Meaning
GET| Read data
POST| Create data
PUT| Update data
DELETE| Delete data

4. What is JSON?

JSON stands for JavaScript Object Notation.

It is a format used to exchange data between applications.

Example:

{
    "name": "Kesha",
    "roll_no": "56",
    "branch": "CE-AIML",
    "email": "kesha@example.com"
}

5. What is a Status Code?

A status code tells us whether an API request was successful or resulted in an error.

Code| Meaning
200| Successful request
201| Resource created
204| Successful request with no response body
400| Bad request
404| Resource not found
422| Invalid input data

BUILDING THE FASTAPI APPLICATION

STEP 1: Create the First FastAPI Application

Open "main.py".

First test application:

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Student Records API"}

What does this code mean?

- "FastAPI()" creates the application.
- "app" stores the application.
- "@app.get("/")" creates a GET route.
- "home()" is the function that runs when the route is requested.
- "return" sends the response.

STEP 2: Run the Application

Make sure the virtual environment is activated.

Run:

uvicorn main:app --reload

Meaning of the command

- "uvicorn" starts the server.
- "main" means the file "main.py".
- "app" means the FastAPI application variable.
- "--reload" automatically restarts the server after code changes.

Open the application

Main URL:

"http://127.0.0.1:8000"

Swagger documentation:

"http://127.0.0.1:8000/docs"

What is Swagger UI?

Swagger UI is an interactive page where we can test API endpoints without writing a separate frontend.
Work Completed

1. Checked Python installation.
2. Created a project folder named "student-api".
3. Created a virtual environment named "venv".
4. Activated the virtual environment.
5. Installed FastAPI.
6. Installed Uvicorn.
7. Installed SQLAlchemy.
8. Created project files.


 PATH PARAMETERS AND QUERY PARAMETERS

1. What is a Path Parameter?

A path parameter is a value included directly in the URL.

Example:

"/hello/Kesha"

Route pattern:

"/hello/{name}"

Here, "Kesha" is the path parameter.

2. What is a Query Parameter?

A query parameter is a value written after "?" in the URL.

Example:

"/students?branch=AIML"

Here:

- "branch" is the parameter name.
- "AIML" is its value.

Assignment practice: Add and test the "/hello/{name}" and branch query routes described in the assignment.

 PYDANTIC AND SCHEMAS

1. What is Pydantic?

Pydantic is a Python library used to validate data.

It checks whether the data received by an API has the expected fields and types.

2. What is a Schema?

A schema defines the structure of API data.

In this project, schemas are written in "schemas.py".

We use two schemas:

- "StudentCreate" – Data received when creating a student.
- "StudentResponse" – Data returned by the API.

3. Code for schemas.py

from pydantic import BaseModel, EmailStr, ConfigDict

class StudentCreate(BaseModel):
    name: str
    roll_no: str
    branch: str
    email: EmailStr

class StudentResponse(BaseModel):
    id: int
    name: str
    roll_no: str
    branch: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)

Important points

- "BaseModel" is used to create Pydantic schemas.
- "str" means string data.
- "int" means integer data.
- "EmailStr" checks email format.
- "StudentCreate" does not require an ID because the database creates it.
- "StudentResponse" includes the ID.



DATABASE CONNECTION

1. What is a Database?

A database stores information so it can be accessed later.

2. What is SQLite?

SQLite is a lightweight database. In this project, the database is stored in a file named:

"students.db"

3. What is SQLAlchemy?

SQLAlchemy is a Python database toolkit that helps Python code communicate with databases

4. Create database.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

Explanation

- "create_engine()" creates the database engine.
- "DATABASE_URL" tells the application where the database is.
- "SessionLocal" creates database sessions.
- "Base" is used as the base for database models.

 CREATE THE STUDENT MODEL

1. What is a Model?

A model is a SQLAlchemy class that represents a database table.

2. Create models.py

from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    _tablename_ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    roll_no = Column(String, unique=True, nullable=False)
    branch = Column(String, nullable=False)
    email = Column(String, nullable=False)

Explanation

- "Student" is the model class.
- "_tablename_" defines the table name.
- "id" is the primary key.
- "name", "roll_no", "branch" and "email" are columns.
- "unique=True" prevents duplicate roll numbers at the database level.
- "nullable=False" means the value cannot be empty.

 CREATE CRUD OPERATIONS

1. What is CRUD?

CRUD means:

- C – Create
- R – Read
- U – Update
- D – Delete

2. Create crud.py

from sqlalchemy.orm import Session
import models
import schemas

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        name=student.name,
        roll_no=student.roll_no,
        branch=student.branch,
        email=student.email
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


def get_students(db: Session):
    return db.query(models.Student).all()


def update_student(db: Session, student_id: int, student: schemas.StudentCreate):
    db_student = get_student(db, student_id)

    if db_student:
        db_student.name = student.name
        db_student.roll_no = student.roll_no
        db_student.branch = student.branch
        db_student.email = student.email

        db.commit()
        db.refresh(db_student)

    return db_student


def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student

Important database operations

- "db.add()" – Adds a record.
- "db.commit()" – Saves changes.
- "db.refresh()" – Refreshes the database object.
- "db.query()" – Starts a database query.
- ".all()" – Returns all matching records.
- ".first()" – Returns the first matching record.
- "db.delete()" – Deletes a record 

 CONNECT EVERYTHING IN main.py

Replace the earlier test code in "main.py" with the complete database-connected application below.

from fastapi import FastAPI, Depends, HTTPException, Response
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, SessionLocal, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Welcome to Student Records API"}


@app.post("/students", response_model=schemas.StudentResponse, status_code=201)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Student).filter(
        models.Student.roll_no == student.roll_no
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Roll number already exists")

    return crud.create_student(db, student)


@app.get("/students", response_model=list[schemas.StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student_by_id(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    old_student = crud.get_student(db, student_id)

    if not old_student:
        raise HTTPException(status_code=404, detail="Student not found")

    duplicate = db.query(models.Student).filter(
        models.Student.roll_no == student.roll_no,
        models.Student.id != student_id
    ).first()

    if duplicate:
        raise HTTPException(status_code=400, detail="Roll number already exists")

    return crud.update_student(db, student_id, student)

return crud.update_student(db, student_id, student)


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.delete_student(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return Response(status_code=204)

Explanation of Important Code

What is Depends?

"Depends()" is a FastAPI feature used to provide resources to an endpoint.

In this project, it provides a database session.

What is get_db()?

It creates a database session, allows the endpoint to use it, and closes it after the request.

What is HTTPException?

It sends an error response when something goes wrong.

What is response_model?

It defines the structure of the response returned by the API.

What is Base.metadata.create_all()?

It creates the database tables if they do not already exist.



 RUN AND TEST THE PROJECT

STEP 1: Activate the Virtual Environment

Open the VS Code terminal inside "student-api".

Run:

.\venv\Scripts\Activate.ps1

Check that "(venv)" appears.

STEP 2: Start the Server

uvicorn main:app --reload

Wait for the message:

Uvicorn running on http://127.0.0.1:8000
Application startup complete.

Keep this terminal open while testing.

STEP 3: Open Swagger

Open:

"http://127.0.0.1:8000/docs"

The API documentation page should display the available endpoints.

STEP 4: Test POST – Add a Student

1. Open "POST /students".
2. Click Try it out.
3. Enter the following JSON:

{
    "name": "Kesha",
    "roll_no": "56",
    "branch": "CE-AIML",
    "email": "kesha@example.com"
}

4. Click Execute.

Expected result: "201 Created".

The response should contain the student's ID and details.

STEP 5: Test GET – View All Students

1. Open "GET /students".
2. Click Try it out.
3. Click Execute.

Expected result: "200 OK".

It should display the saved student records.

STEP 6: Test GET by ID

1. Open "GET /students/{student_id}".
2. Click Try it out.
3. Enter the student ID, for example "1".
4. Click Execute.

Expected result: "200 OK" if that student exists.

 SATP 7: Test PUT – Update Student

1. Open "PUT /students/{student_id}".
2. Click Try it out.
3. Enter the student ID.
4. Enter the updated JSON.
5. Click Execute.

Example:

{
    "name": "Kesha Rana",
    "roll_no": "56",
    "branch": "CE-AIML",
    "email": "kesha@example.com"
}

Expected result: "200 OK".

 STEP8 :Test DELETE – Delete Student

1. Open "DELETE /students/{student_id}".
2. Click Try it out.
3. Enter the student ID.
4. Click Execute.

Expected result: "204 No Content".

After deleting, use "GET /students" to check that the student is no longer listed.

 Check Database Persistence

1. Stop the server by pressing "Ctrl + C".
2. Start it again:

uvicorn main:app --reload

3. Open Swagger.
4. Use "GET /students".

The records should remain because they are stored in "students.db", not just in a temporary Python list.


 ERRORS WE FACED AND HOW TO SOLVE THEM

ERROR 1: FastAPI Module Not Found

Error example:

ModuleNotFoundError: No module named 'fastapi'

Reason: FastAPI was not installed in the active Python environment.

Solution:

Activate the virtual environment:

.\venv\Scripts\Activate.ps1

Install FastAPI:

pip install fastapi

If other packages are missing, install them too:

pip install uvicorn sqlalchemy email-validator

ERROR 2: Uvicorn Command Not Found

Reason: Uvicorn is not installed in the active environment or the virtual environment is not activated.

Solution:

pip install uvicorn

Then run:

uvicorn main:app --reload

If necessary, use:

python -m uvicorn main:app --reload

ERROR 3: Virtual Environment Activation Problem

Reason: PowerShell may block script execution.

Solution:

Run:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force

Then:

.\venv\Scripts\Activate.ps1

ERROR 4: Application Does Not Open

Check these points:

1. Is the server running?
2. Does the terminal show the Uvicorn running message?
3. Is the URL correct?
4. Are you opening the correct port?

Try:

"http://127.0.0.1:8000"

Swagger:

"http://127.0.0.1:8000/docs"

ERROR 5: Address Already in Use

Reason: Another server may already be running on port 8000.

Solution:

1. Go to the terminal running the old server.
2. Press "Ctrl + C".
3. Start the server again.

Alternatively:

uvicorn main:app --reload --port 8001

Then open:

"http://127.0.0.1:8001/docs"

ERROR 6: Changes Are Not Showing

Reason: The server may not have restarted after a code change.

Solution:

Run the server with:

uvicorn main:app --reload

If necessary, stop it with "Ctrl + C" and start it again.

ERROR 7: ModuleNotFoundError for My Own Files

Reason: Python cannot find one of the project files.

Solution:

1. Check that all five Python files are in the same project folder.
2. Check spelling: "main.py", "database.py", "models.py", "schemas.py", "crud.py".
3. Open the terminal inside "student-api".
4. Run the application from that folder.

ERROR 8: 422 Validation Error

Reason: The submitted JSON does not match the schema.

Possible causes:

- A required field is missing.
- A field has the wrong data type.
- Email format is invalid.
- A field name is incorrect.

Solution: Compare the JSON with the "StudentCreate" schema and correct the values.

ERROR 9: Student Not Found – 404

Reason: The requested student ID does not exist.

Solution:

1. Run "GET /students".
2. Check the available student IDs.
3. Use an existing ID.

ERROR 10: Duplicate Roll Number – 400

Reason: A student already has the same roll number.

Solution: Use a different roll number when creating a new student.

ERROR 11: Email Validation Problem

Reason: The email validator package may not be installed.

Solution:

pip install email-validator

Then restart the server.

ERROR 12: No Such Table: Students

Reason: The database table was not created.

Solution:

Check that "main.py" contains:

Base.metadata.create_all(bind=engine)

Also check that "models.py" is imported before the table creation line.

ERROR 13: Old Database Columns or Old Test Data

Reason: The existing SQLite database may have been created using an older model.

Solution for a learning project:

1. Stop the server.
2. If the database contains only disposable test data, delete
RROR 13: Old Database Columns or Old Test Data

Reason: The existing SQLite database may have been created using an older model.

Solution for a learning project:

1. Stop the server.
2. If the database contains only disposable test data, delete "students.db".
3. Start the server again.
4. The table will be created using the current model.

Important: Deleting "students.db" removes the student records stored in it. Do not delete it if you need to keep your data.

ERROR 14: POST Data Disappears After Restart

Reason: Earlier, the project used a temporary Python list to store student information. A list is reset when the application restarts.

Solution: Use SQLite and SQLAlchemy so student information is saved in the database.

                                                 GIT AND GITHUB

1. What is Git?

Git is a version control system. It tracks changes made to project files.

2. What is GitHub?

GitHub is an online platform where we can store and share Git repositories.

3. What is a Commit?

A commit saves a version of the project changes.

4. What is Push?

Push uploads local commits to GitHub.

5. Check Git Installation

git --version

If Git is not recognized, install Git for Windows and reopen VS Code.

6. Initialize Git

Run these commands from the project folder:

git init
git add .
git commit -m "Initial project setup"

7. Connect GitHub Repository

Create a new repository on GitHub.

Copy its repository URL and run:

git remote add origin YOUR_GITHUB_REPOSITORY_URL
git branch -M main
git push -u origin main

Replace "YOUR_GITHUB_REPOSITORY_URL" with the actual URL copied from GitHub.

8. Save Later Changes

After completing a project step:

git add .
git commit -m "Completed database connection"
git push

Use a meaningful commit message for each completed step.

9. .gitignore

The ".gitignore" file tells Git which files should not be uploaded.

My ".gitignore" content:

venv/
_pycache_/
*.pyc
students.db

Why ignore these files?

- "venv/" contains the local virtual environment.
- "_pycache_/" contains Python cache files.
- "*.pyc" contains compiled Python files.
- "students.db" contains the local database.
 requirements.txt

What is requirements.txt?

It stores the Python packages needed to run the project.

Create or update it using:

pip freeze > requirements.txt

To install packages later:

pip install -r requirements.txt


 README.md

The README file explains the project to someone visiting the GitHub repository.

It should include:

1. Project title.
2. Project description.
3. Technologies used.
4. Project features.
5. Installation instructions.
6. How to run the application.
7. Swagger documentation URL.

Example run instructions:

python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload

Swagger URL:

"http://127.0.0.1:8000/docs"

Commands Used

python --version
python -m venv venv
pip install fastapi uvicorn sqlalchemy
pip freeze > requirements.txt
pip list

