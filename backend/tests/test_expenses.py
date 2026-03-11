import pytest


@pytest.mark.asyncio
async def test_create_expense_success(client, auth_headers):
    payload = {
        "title": "Test Business Trip",
        "category": "travel",
        "amount": 7500.50,
        "currency": "INR",
        "description": "Flight and taxi for business meeting",
        "receipt_number": "RCP-001",
        "expense_date": "2026-03-10",
    }
    response = await client.post(
        "/api/v1/expenses", json=payload, headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "expense_id" in data["data"]
    assert data["data"]["status"] == "pending"
    assert data["data"]["amount"] == 7500.50


@pytest.mark.asyncio
async def test_create_expense_missing_title(client, auth_headers):
    payload = {"category": "travel", "amount": 100, "expense_date": "2026-03-10"}
    response = await client.post(
        "/api/v1/expenses", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_expense_zero_amount(client, auth_headers):
    payload = {
        "title": "Zero Amount Expense",
        "category": "meals",
        "amount": 0,
        "description": "This should fail",
        "expense_date": "2026-03-10",
    }
    response = await client.post(
        "/api/v1/expenses", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_expense_negative_amount(client, auth_headers):
    payload = {
        "title": "Negative Amount Expense",
        "category": "meals",
        "amount": -50,
        "description": "This should fail",
        "expense_date": "2026-03-10",
    }
    response = await client.post(
        "/api/v1/expenses", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_list_expenses_success(client, auth_headers):
    response = await client.get("/api/v1/expenses", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_expenses_with_filter(client, auth_headers):
    response = await client.get(
        "/api/v1/expenses?status=pending&category=travel", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_expense_not_found(client, auth_headers):
    response = await client.get(
        "/api/v1/expenses/000000000000000000000000", headers=auth_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_expense_success(client, auth_headers, sample_expense):
    expense_id = str(sample_expense["_id"])
    response = await client.get(
        f"/api/v1/expenses/{expense_id}", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["expense_id"] == sample_expense["expense_id"]


@pytest.mark.asyncio
async def test_stub_approve_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/expenses/fakeid/approve", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_stub_reject_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/expenses/fakeid/reject", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/expenses")
    assert response.status_code in [403, 422]
