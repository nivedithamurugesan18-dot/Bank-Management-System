# 🏦 SecureBank – Python Backend Development

## 📌 Project Overview

**SecureBank** is a Python-based banking application developed as part of a weekly Python Backend Development program.

The project is developed step by step over multiple weeks. It starts as a simple console-based banking application and gradually evolves into a structured backend application with persistence, FastAPI, database integration, validation, and error handling.

By the end of **Week 8**, the project includes:

* Account management
* Deposits and withdrawals
* Money transfers
* Transaction reversal
* Customer account indexing
* Sorted account statements
* JSON data persistence
* Repository-based architecture
* FastAPI endpoints
* Layered architecture
* SQLite/PostgreSQL database support
* Pydantic validation
* Global exception handling

---

# 🎯 Project Objectives

The main objectives of this project are:

* Strengthen Python programming fundamentals
* Build a real-world banking application
* Understand data structures and their practical usage
* Learn backend development concepts step by step
* Implement data persistence
* Develop REST APIs using FastAPI
* Understand layered backend architecture
* Implement proper validation and error handling

---

# 📅 Weekly Development Progress

## Week 1 – Account Fundamentals

Built the basic **console-based banking application** using Python.

### Features

* Create account
* Deposit money
* Withdraw money
* Check balance
* Close account

### Concepts Used

* Python Dictionary
* `@dataclass`
* While loop
* User input
* Custom exceptions

The account data is stored in an in-memory dictionary for fast access by account ID.

---

## Week 2 – Transfers & Reversals

Extended the banking application with transaction-related features.

### Features Added

* Transfer money between accounts
* Reverse the last transaction
* Search accounts by customer name
* Transaction history

### Concepts Used

* `dict`
* `defaultdict`
* `@dataclass`
* Transaction tracking
* Manual rollback

The transfer operation is designed so that a failed transfer does not partially modify the accounts.

---

## Week 3 – Sorted Statements & Range Queries

Added sorted account and transaction operations.

### Features Added

* Sort accounts by ID
* Sort accounts by balance
* Generate transaction statements
* Search transactions within a date range

### Concepts Used

* `bisect`
* `bisect.insort()`
* `SortedDict`
* `.irange()`
* `timeit`

A benchmark was also introduced to compare insertion performance between different sorted structures.

---

## Week 4 – JSON Persistence

The application was upgraded so that data can survive after the program is restarted.

### Features Added

* Save account data
* Save transaction history
* Load data after restart
* Repository abstraction

### Technologies / Concepts

* `json`
* `dataclasses`
* `pathlib`
* Abstract Base Classes
* Pydantic models
* Repository pattern

The JSON repository acts as a bridge toward future database integration.

---

## Week 5 – FastAPI Foundation

The banking application was started as a REST API using FastAPI.

### API Features

* `GET /accounts`
* `GET /accounts/{id}`

### Technologies

* FastAPI
* Uvicorn
* Pydantic
* Dependency Injection
* Swagger/OpenAPI documentation

The API can be tested using FastAPI's interactive `/docs` interface.

---

## Week 6 – Layered Architecture

The application was reorganized into separate backend layers.

### Architecture

```text
Router
   ↓
Service
   ↓
Repository
```

### Features

* Full CRUD operations
* Transfer functionality
* Transaction reversal
* Dependency injection

### Concepts

* `APIRouter`
* `Depends()`
* `HTTPException`
* Service layer
* Repository layer
* Separation of concerns

Business logic is kept inside the service layer rather than directly inside the API routes.

---

## Week 7 – Database Integration

The JSON repository was replaced with real database persistence.

### Technologies

* SQLAlchemy
* SQLite
* PostgreSQL

### Features

* Store accounts in a database
* Retrieve accounts
* Filter account data
* Persistent data across application restarts

SQLAlchemy ORM is used instead of writing raw SQL queries.

---

## Week 8 – Validation & Exception Handling

The application was improved with proper input validation and centralized error handling.

### Features

* Validate request data
* Reject invalid amounts
* Handle insufficient funds
* Handle missing accounts
* Return structured error responses
* Global exception handlers

### Technologies

* Pydantic v2
* `Field`
* `field_validator`
* FastAPI exception handlers
* `HTTPException`

Invalid requests are handled with appropriate HTTP responses instead of producing raw server tracebacks.

---

# 🛠️ Technologies Used

* **Python**
* **FastAPI**
* **Pydantic**
* **SQLAlchemy**
* **SQLite**
* **PostgreSQL**
* **JSON**
* **Git**
* **GitHub**
* **VS Code**

---

# 🏗️ Development Journey

```text
Week 1
Console Banking Application
        ↓
Week 2
Transfers + Reversals
        ↓
Week 3
Sorted Statements
        ↓
Week 4
JSON Persistence
        ↓
Week 5
FastAPI
        ↓
Week 6
Layered Architecture
        ↓
Week 7
SQLAlchemy + Database
        ↓
Week 8
Validation + Exception Handling
```

---

# 📂 Project Evolution

The project is continuously improved every week instead of creating a completely new application.

```text
SecureBank
│
├── Console Application
│
├── Transaction Management
│
├── Sorted Statements
│
├── JSON Persistence
│
├── FastAPI
│
├── Layered Architecture
│
├── Database
│
└── Validation & Exception Handling
```

---

# 🔐 Current Status – Week 8

The SecureBank application has progressed from a basic Python console application into a structured backend system with:

✅ Account Management
✅ Deposit & Withdrawal
✅ Money Transfer
✅ Transaction Reversal
✅ Customer Indexing
✅ Sorted Statements
✅ JSON Persistence
✅ FastAPI REST API
✅ Layered Architecture
✅ SQLAlchemy Database
✅ Pydantic Validation
✅ Global Exception Handling

---

# 📚 Learning Outcome

Through this project, I have gained practical experience in:

* Python programming
* Object-oriented programming
* Data structures
* Exception handling
* File persistence
* REST API development
* Backend architecture
* Database integration
* Data validation
* Git and GitHub

---

# 🚀 Future Development

The project will continue to be enhanced in the upcoming weeks with:

* Password hashing
* User authentication
* JWT authentication
* Role-based authorization
* Automated testing
* API documentation and pagination
* Docker containerization
* Production-style deployment

---

# 👩‍💻 Development

**Project:** SecureBank
**Program:** Python Backend Developer
**Development Environment:** VS Code
**Version Control:** Git & GitHub

This project is being developed incrementally as part of a weekly backend development program.
