
# GreenLeaf Grocers
### Inventory & Sales Management System with Analytics Dashboard

## 1. Project Overview

GreenLeaf Grocers is a Python-based web application designed to manage grocery store operations.

It helps administrators manage products, suppliers, inventory, billing, sales records and business analytics through a centralized system.

## 2. Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- SQLite Database
- HTML
- CSS
- JavaScript
- Chart.js
- Pytest

## 3. Key Features

- Admin and user authentication
- Product management (Add, Edit, Delete, Search)
- Supplier management
- Inventory management
- Low-stock alerts
- Product expiry alerts
- Billing system
- Automatic stock deduction after billing
- Sales history
- Daily and monthly sales reports
- Analytics dashboard
- Top-selling products analysis
- Category-wise sales analysis
- CSV product import and export
- Automated testing

## 4. Project Structure

```text
greenleaf-grocers/
│
├── app/
│   ├── templates/
│   ├── static/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
│
├── tests/
│   └── test_app.py
│
├── config.py
├── run.py
├── create_admin.py
├── requirements.txt
├── README.md
└── greenleaf.db
```

## 5. Installation

Clone or download the project.

Open the project folder in VS Code.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 6. Run the Application

Create the admin account if it does not already exist:

```bash
python create_admin.py
```

Start the Flask application:

```bash
python run.py
```

Open your browser and visit:

http://127.0.0.1:5000

## 7. Default Admin Login

Username: admin

Password: Admin@123

Change the default password before deploying the application.

## 8. Run Automated Tests

Execute:

```bash
python -m pytest tests/test_app.py -v
```

Current test milestone: 10 passing tests.

## 9. Project Objective

The objective is to simplify grocery store management by integrating inventory tracking, billing, sales reporting and analytics into one web-based application.

## 10. Developed Using

Python, Flask and SQLite.
