# Tourism Ticketing Counter System

A backend REST API developed using **FastAPI**, **SQLAlchemy**, and **Microsoft SQL Server** for managing ticket sales at a tourism ticket counter.

The application follows a layered architecture using Repository and Service patterns to provide a clean, scalable, and maintainable codebase.

---

## Project Overview

The Tourism Ticketing Counter System is designed to manage ticket operations for tourist attractions.

Currently implemented features include:

- Ticket Type Management
- Role Management
- User Management
- RESTful APIs with Swagger Documentation
- SQL Server Database Integration
- Soft Delete Functionality

Future enhancements will include authentication, ticket sales, visitor management, reporting, and receipt generation.

---

## Technology Stack

- Python 3.11
- FastAPI
- SQLAlchemy ORM
- Microsoft SQL Server
- PyODBC
- Pydantic
- Uvicorn

---

## Project Structure

```
Ticketing_Counter_System
│
├── app
│   ├── api
│   │   └── routes
│   │
│   ├── database
│   │
│   ├── models
│   │
│   ├── repositories
│   │
│   ├── schemas
│   │
│   ├── services
│   │
│   └── main.py
│
├── create_tables.py
├── requirements.txt
└── README.md
```

---

## Architecture

The project follows a layered architecture.

```
Client (Swagger / Frontend)
            │
            ▼
        API Routes
            │
            ▼
        Service Layer
            │
            ▼
     Repository Layer
            │
            ▼
      SQLAlchemy Models
            │
            ▼
      Microsoft SQL Server
```

This separation keeps business logic independent from database operations and improves maintainability.

---

## Modules Completed

### Ticket Type

- Create Ticket Type
- Get All Ticket Types
- Get Ticket Type by ID
- Update Ticket Type
- Deactivate Ticket Type

---

### Role

- Create Role
- Get All Roles
- Get Role by ID
- Update Role
- Deactivate Role

---

### User

- Create User
- Get All Users
- Get User by ID
- Update User
- Deactivate User

---

## Features

- Layered Architecture
- Repository Pattern
- Service Layer
- RESTful APIs
- Swagger UI
- Soft Delete
- SQL Server Integration
- Pydantic Validation

---

## API Documentation

After starting the application, Swagger UI is available at:

```
http://127.0.0.1:8000/docs
```

Alternative ReDoc documentation:

```
http://127.0.0.1:8000/redoc
```

---

## Running the Project

### Create Virtual Environment

```bash
python -m venv my_ticketing_env
```

Activate

Windows

```bash
my_ticketing_env\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run Application

```bash
uvicorn app.main:app --reload
```

---

## Database

Database: Microsoft SQL Server

ORM: SQLAlchemy

Driver: PyODBC

Tables currently implemented:

- Roles
- Users
- Ticket Types

---

## Current Status

| Module | Status |
|---------|--------|
| Ticket Types | Completed |
| Roles | Completed |
| Users | Completed |
| Authentication | In Progress |
| Visitor Management | Planned |
| Ticket Sales | Planned |
| Reports | Planned |

---

## Future Enhancements

- JWT Authentication
- Password Hashing
- Role-Based Authorization
- Visitor Management
- Ticket Sales
- Payment Tracking
- Receipt Printing
- Daily Collection Reports
- Dashboard Analytics
- Exception Handling Middleware
- Logging
- Alembic Database Migrations
- Docker Support

---

## Author

Developed by **Ravi Garimella**

Learning Project using FastAPI, SQLAlchemy, and Microsoft SQL Server.
