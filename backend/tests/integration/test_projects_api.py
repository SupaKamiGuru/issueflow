from __future__ import annotations


def test_create_project_with_owner(client) -> None:
    user_response = client.post(
        "/users",
        json={"name": "Owner", "email": "owner@example.com"},
    )
    owner_id = user_response.json()["id"]

    response = client.post(
        "/projects",
        json={
            "name": "AI-assisted Capstone",
            "description": "Main project",
            "owner_id": owner_id,
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "AI-assisted Capstone"
    assert data["owner_id"] == owner_id

    detail_response = client.get(f"/projects/{data['id']}")
    assert detail_response.status_code == 200
    assert detail_response.json()["id"] == data["id"]


def test_get_projects_endpoint(client) -> None:
    owner_response = client.post(
        "/users",
        json={"name": "Owner", "email": "owner@example.com"},
    )
    owner_id = owner_response.json()["id"]
    project_response = client.post(
        "/projects",
        json={
            "name": "Project One",
            "description": None,
            "owner_id": owner_id,
        },
    )
    project_id = project_response.json()["id"]

    response = client.get("/projects")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == project_id
    assert data[0]["owner_id"] == owner_id
