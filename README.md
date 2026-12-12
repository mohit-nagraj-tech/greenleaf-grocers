# GreenLeaf Grocers
### Inventory & Sales Management System with Analytics Dashboard

GreenLeaf Grocers is a web-based grocery store management application built with Python and Flask. It brings product management, supplier management, inventory monitoring, billing, sales reports, and business analytics into one responsive dashboard.

**Live Application:** https://greenleaf-grocers-j5s6.onrender.com  
**GitHub Repository:** https://github.com/mohit-nagraj-tech/greenleaf-grocers

## Overview

The application helps grocery store administrators manage daily operations through a centralized platform. It supports inventory tracking, customer billing, sales history, reporting, and visual analytics.

## Features

- Admin authentication and protected pages
- Product management: add, edit, delete and search
- Supplier management
- Inventory and stock monitoring
- Low-stock alerts and expiry information
- Multi-product billing system
- Automatic stock deduction after billing
- Receipt generation
- Sales history
- Daily and monthly sales reports
- Interactive analytics dashboard
- Best-selling product analysis
- Category-wise sales analysis
- CSV product import and export
- Responsive user interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Flask-SQLAlchemy | Database ORM |
| Flask-Login | Authentication |
| SQLite | Local development |
| PostgreSQL (Neon) | Production database |
| HTML, CSS, JavaScript | Frontend |
| Bootstrap | Responsive UI |
| Chart.js | Data visualization |
| Gunicorn | Production server |
| Render | Hosting |
| Pytest | Automated testing |

## Project Structure

```text
greenleaf-grocers/
├── app/
│   ├── templates/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
├── tests/
│   └── test_app.py
├── config.py
├── create_admin.py
├── migrate_to_neon.py
├── render.yaml
├── requirements.txt
├── run.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mohit-nagraj-tech/greenleaf-grocers.git
cd greenleaf-grocers
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
pip install pytest
```

### 5. Configure the database

By default, the application uses SQLite locally.

To use PostgreSQL locally, configure the `DATABASE_URL` environment variable with your PostgreSQL connection string. Never commit database credentials.

### 6. Create an administrator account

```bash
python create_admin.py
```

The script securely prompts for an administrator password.

### 7. Run the application

```bash
python run.py
```

Open:

`http://127.0.0.1:5000`

## Automated Testing

Run the test suite:

```bash
python -m pytest tests/test_app.py -v
```

The current test module contains 10 checks covering login-page access, home-page redirection, and authentication protection for important routes.

## Deployment

The application is deployed using:

- **Render:** Flask web application hosting
- **Neon PostgreSQL:** Persistent production database
- **Gunicorn:** Production WSGI server

The deployment configuration is maintained in `render.yaml`.

Production environment variables:

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Session security |
| `DATABASE_URL` | PostgreSQL connection |
| `SESSION_COOKIE_SECURE` | Secure HTTPS cookies |
| `PYTHON_VERSION` | Python runtime |

Keep all credentials in the hosting provider's environment settings, not in source code or GitHub.

**Free-tier note:** Render free services may spin down after inactivity, causing slower first requests. Free database services also have usage limits.

## Database Migration

The project includes `migrate_to_neon.py`, which was used to transfer existing SQLite records to Neon PostgreSQL while preserving record IDs.

This is a one-time migration utility and should not be rerun against a database that already contains the migrated records.

## Project Objective

GreenLeaf Grocers demonstrates practical full-stack development using Python, Flask, relational databases, authentication, CRUD operations, inventory workflows, billing, reporting, data visualization, and cloud deployment.

## Developer

**GitHub:** https://github.com/mohit-nagraj-tech/greenleaf-grocers

**Live Project:** https://greenleaf-grocers-j5s6.onrender.com

## 📸 Screenshots

### 1. Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. Product Management
![Products](screenshots/products.png)

### 3. Supplier Management
![Suppliers](screenshots/suppliers.png)

### 4. Inventory Management
![Inventory](screenshots/inventory.png)

### 5. Billing System
![Billing](screenshots/billing.png)

### 6. Sales History
![Sales History](screenshots/sales-history.png)

### 7. Sales Reports
![Sales Reports](screenshots/sales-reports.png)

### 8. Analytics Dashboard
![Analytics](screenshots/analytics.png)
