from __future__ import annotations


def test_create_user_endpoint(client) -> None:
    response = client.post(
        "/users",
        json={"name": "Alice Developer", "email": "alice@example.com"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice Developer"
    assert data["email"] == "alice@example.com"
    assert data["id"]

    detail_response = client.get(f"/users/{data['id']}")
    assert detail_response.status_code == 200
    assert detail_response.json()["id"] == data["id"]


def test_get_users_endpoint(client) -> None:
    create_response = client.post(
        "/users",
        json={"name": "Bob Productowner", "email": "bob@example.com"},
    )
    user_id = create_response.json()["id"]

    response = client.get("/users")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == user_id
    assert data[0]["name"] == "Bob Productowner"
