
import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        yield client


# Test 1: Home page redirects to Login
def test_home_redirects_to_login(client):
    response = client.get("/")

    assert response.status_code == 302
    assert "/login" in response.location


# Test 2: Dashboard requires Login
def test_dashboard_requires_login(client):
    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "/login" in response.location
# Test 3: Login page opens successfully
def test_login_page_loads(client):
    response = client.get("/login")

    assert response.status_code == 200


# Test 4: Products page requires Login
def test_products_requires_login(client):
    response = client.get("/products")

    assert response.status_code == 302
    assert "/login" in response.location

# Test 5: Sales Reports requires Login
def test_sales_reports_requires_login(client):
    response = client.get("/sales-reports")

    assert response.status_code == 302
    assert "/login" in response.location


# Test 6: Analytics requires Login
def test_analytics_requires_login(client):
    response = client.get("/analytics")

    assert response.status_code == 302
    assert "/login" in response.location

# Test 7: Billing page requires Login
def test_billing_requires_login(client):
    response = client.get("/billing")

    assert response.status_code == 302
    assert "/login" in response.location


# Test 8: Inventory page requires Login
def test_inventory_requires_login(client):
    response = client.get("/inventory")

    assert response.status_code == 302
    assert "/login" in response.location

# Test 9: CSV Export requires Login
def test_export_products_requires_login(client):
    response = client.get("/export-products")

    assert response.status_code == 302
    assert "/login" in response.location


# Test 10: CSV Import requires Login
def test_import_products_requires_login(client):
    response = client.post("/import-products")

    assert response.status_code == 302
    assert "/login" in response.location
