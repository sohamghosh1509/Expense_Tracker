# Expense Tracker – Full Stack Application

A minimal full-stack personal expense tracker that allows users to record, view, filter, and summarize expenses.  
The application is designed to behave correctly under real-world conditions such as page refreshes, retries, and slow networks.

---

## Features

### Backend (FastAPI)
- Create a new expense (`POST /expenses`)
- List expenses (`GET /expenses`)
- Filter by category
- Sort by date (newest first)
- Idempotent expense creation to prevent duplicates on retries
- Precise monetary handling using decimal values

### Frontend (React)
- Add expenses via a simple form
- View expenses in a table
- Filter expenses by category
- Sort expenses by date
- Display total of currently visible expenses
- Minimal, clear UI with no unnecessary tooling

---

## Tech Stack

### Backend
- Python
- FastAPI
- MongoDB (MongoDB Atlas)
- Motor (async MongoDB driver)

### Frontend
- React (via browser CDN)
- Plain HTML, CSS, and JavaScript
- No build tools or bundlers

### Deployment
- Backend: **Render**
- Database: **MongoDB Atlas**
- Frontend: **GitHub Pages**

---

## Backend API

### Create Expense

POST /expenses

**Request Body**
```json
{
  "amount": 123.45,
  "category": "Food",
  "description": "Lunch",
  "date": "2026-02-01"
}
```
### List Expenses
GET /expenses

**Optional Query Parameters**
- category – filter by category
- sort=date_desc – sort by newest date first

## Project Structure

```text
.
├── backend/
│   ├── main.py
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   ├── api.js
│   └── styles.css
│
└── README.md
```

## Money Handling
Monetary values are handled using Python’s Decimal type and stored in MongoDB as Decimal128.
This avoids floating-point precision errors and ensures correctness when summing and aggregating expenses.

## Idempotency
To handle retries, refreshes, and duplicate submissions:
- The client sends an Idempotency-Key header with each POST /expenses request.
- The backend stores and reuses the result for duplicate keys.
- This prevents duplicate expense creation under unreliable network conditions.

## Design Decisions & Trade-offs
- Minimal frontend tooling was chosen to keep focus on application logic rather than build configuration.
- MongoDB was selected for flexible schema and ease of deployment.
- Decimal128 was used for accurate money handling.
- Styling was kept intentionally simple to prioritize correctness and clarity.

## What Was Intentionally Not Done
- Authentication and user accounts
- Pagination for large datasets
- Advanced UI styling or animations
- Extensive automated tests (due to timeboxing)

### Nice-to-Have Features Implemented
- Frontend validation for required fields and non-negative amounts

## Live Application
- **Frontend**: https://sohamghosh1509.github.io/expense_tracker/

- **Backend**: https://<service-name>.onrender.com
