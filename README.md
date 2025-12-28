# Pharmacy REST API (Final Project)

## Project Description
This project is a REST API for managing pharmacy data.  
It was developed as a final project for the SQL / Databases course.

The system allows:
- managing medicines and pharmacies
- tracking medicine availability and prices
- performing analytical queries using SQL
- searching data using full-text and JSON-based search

---

## Technology Stack
- **Python 3**
- **FastAPI**
- **PostgreSQL**
- **SQLAlchemy**
- **Alembic**
- **pg_trgm + GIN indexes**
- **Git**

---

## Database Structure

### Main entities:
- **Medicine**
- **Pharmacy**
- **Availability** (many-to-many relationship)

### Key features:
- Foreign key relationships
- JSONB field (`extra_info`) for flexible data storage
- Indexes for performance optimization

---

## Migrations
Database schema is managed using **Alembic**.

Implemented migrations:
1. Initial tables creation
2. GIN and pg_trgm indexes for full-text and JSON search

---

## API Functionality

### CRUD Operations
- Create, read, update, delete medicines
- Pagination support for list endpoints

### Advanced Queries
- JOIN queries between medicines and pharmacies
- GROUP BY queries with aggregate functions (AVG, MIN, MAX, COUNT)
- Conditional UPDATE queries

### Search
- Trigram-based search by medicine name
- JSON-based search using `extra_info` field

---

## API Documentation
After starting the server, interactive API documentation is available at:http://127.0.0.1:8000/docs
