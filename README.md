# GreenLeaf Grocers
### Inventory & Sales Management System with Analytics Dashboard

A web-based grocery store management application built using Python, Flask and SQLite. GreenLeaf Grocers simplifies daily store operations through centralized product management, inventory tracking, billing, sales reporting and business analytics.

## 1. Project Overview

GreenLeaf Grocers is designed to help grocery store administrators manage their business efficiently through an easy-to-use web interface.

The application integrates inventory management, supplier management, billing and sales analytics into one centralized platform.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Flask-SQLAlchemy | Database management |
| Flask-Login | User authentication |
| SQLite | Database |
| HTML & CSS | Frontend design |
| JavaScript | Interactive functionality |
| Bootstrap | Responsive UI |
| Chart.js | Data visualization |
| Pytest | Automated testing |

## 3. Key Features

- Admin and user authentication
- Product management (Add, Edit, Delete and Search)
- Supplier management
- Inventory and stock management
- Low-stock alerts
- Product expiry alerts
- Multi-product billing system
- Automatic stock deduction after billing
- Receipt generation
- Sales history
- Daily and monthly sales reports
- Interactive analytics dashboard
- Top-selling products analysis
- Category-wise sales analysis
- CSV product import and export
- Automated application testing
- Responsive dashboard interface

## 4. Project Structure

```text
greenleaf-grocers/
│
├── app/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
│
├── tests/
│   └── test_app.py
│
├── config.py
├── create_admin.py
├── requirements.txt
├── run.py
├── README.md
└── .gitignore
```

The SQLite database is generated locally and is not required to be committed to GitHub.

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/mohit-nagraj-tech/greenleaf-grocers.git
```

### Step 2: Open the project folder

```bash
cd greenleaf-grocers
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Run the Application

Create the administrator account:

```bash
python create_admin.py
```

Start the Flask application:

```bash
python run.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

Use the administrator credentials configured for your local application.

## 7. Run Automated Tests

Execute the following command:

```bash
python -m pytest tests/test_app.py -v
```

**Testing milestone:** 10 passing tests (as recorded in the current project documentation).

## 8. Project Objective

The objective of GreenLeaf Grocers is to simplify grocery store operations by integrating inventory tracking, billing, sales reporting and analytics into one web-based management system.

It demonstrates practical implementation of Python programming, database management, backend development, frontend design and data visualization.

## 9. Developer

**Developed using:** Python, Flask, SQLite, HTML, CSS and JavaScript.

**Repository:** [GreenLeaf Grocers on GitHub](https://github.com/mohit-nagraj-tech/greenleaf-grocers)
