from __future__ import annotations


def _create_user(client, name: str, email: str) -> str:
    response = client.post("/users", json={"name": name, "email": email})
    assert response.status_code == 201
    return response.json()["id"]


def _create_project(client, owner_id: str, name: str = "Project") -> str:
    response = client.post(
        "/projects",
        json={
            "name": name,
            "description": "Demo project",
            "owner_id": owner_id,
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def _create_ticket(client, project_id: str, user_id: str) -> dict[str, object]:
    response = client.post(
        "/tickets",
        json={
            "project_id": project_id,
            "title": "Implement ticket workflow",
            "description": "Track the first workflow",
            "priority": "HIGH",
            "assignee_id": user_id,
            "created_by_id": user_id,
        },
    )
    assert response.status_code == 201
    return response.json()


def test_create_ticket_endpoint(client) -> None:
    user_id = _create_user(client, "Alice", "alice@example.com")
    project_id = _create_project(client, user_id)

    response = client.post(
        "/tickets",
        json={
            "project_id": project_id,
            "title": "Implement ticket workflow",
            "description": "Track the first workflow",
            "priority": "HIGH",
            "assignee_id": user_id,
            "created_by_id": user_id,
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["project_id"] == project_id
    assert data["title"] == "Implement ticket workflow"
    assert data["status"] == "OPEN"
    assert data["priority"] == "HIGH"
    assert data["assignee_id"] == user_id

    detail_response = client.get(f"/tickets/{data['id']}")
    assert detail_response.status_code == 200
    assert detail_response.json()["id"] == data["id"]


def test_get_tickets_endpoint(client) -> None:
    user_id = _create_user(client, "Alice", "alice@example.com")
    project_id = _create_project(client, user_id)
    created_ticket = _create_ticket(client, project_id, user_id)

    response = client.get("/tickets")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == created_ticket["id"]
    assert data[0]["status"] == "OPEN"


def test_change_ticket_status_endpoint(client) -> None:
    user_id = _create_user(client, "Alice", "alice@example.com")
    project_id = _create_project(client, user_id)
    created_ticket = _create_ticket(client, project_id, user_id)

    response = client.patch(
        f"/tickets/{created_ticket['id']}/status",
        json={"new_status": "IN_PROGRESS", "changed_by_id": user_id},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "IN_PROGRESS"
    assert data["id"] == created_ticket["id"]


def test_add_comment_endpoint(client) -> None:
    user_id = _create_user(client, "Alice", "alice@example.com")
    project_id = _create_project(client, user_id)
    created_ticket = _create_ticket(client, project_id, user_id)

    response = client.post(
        f"/tickets/{created_ticket['id']}/comments",
        json={"author_id": user_id, "body": "Looks good to me."},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["ticket_id"] == created_ticket["id"]
    assert data["author_id"] == user_id
    assert data["body"] == "Looks good to me."

    list_response = client.get(f"/tickets/{created_ticket['id']}/comments")
    assert list_response.status_code == 200
    comments = list_response.json()
    assert len(comments) == 1
    assert comments[0]["id"] == data["id"]
