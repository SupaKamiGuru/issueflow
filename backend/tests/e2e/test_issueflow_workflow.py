from __future__ import annotations


def test_issueflow_complete_workflow(client) -> None:
    user_response = client.post(
        "/users",
        json={"name": "Alice Developer", "email": "alice@example.com"},
    )
    assert user_response.status_code == 201
    user_id = user_response.json()["id"]

    project_response = client.post(
        "/projects",
        json={
            "name": "AI-assisted Capstone",
            "description": "Main project",
            "owner_id": user_id,
        },
    )
    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    ticket_response = client.post(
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
    assert ticket_response.status_code == 201
    ticket_data = ticket_response.json()
    ticket_id = ticket_data["id"]
    assert ticket_data["status"] == "OPEN"

    change_response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"new_status": "IN_PROGRESS", "changed_by_id": user_id},
    )
    assert change_response.status_code == 200
    assert change_response.json()["status"] == "IN_PROGRESS"

    comment_response = client.post(
        f"/tickets/{ticket_id}/comments",
        json={"author_id": user_id, "body": "Workflow is ready for review."},
    )
    assert comment_response.status_code == 201
    assert comment_response.json()["ticket_id"] == ticket_id

    detail_response = client.get(f"/tickets/{ticket_id}")
    comments_response = client.get(f"/tickets/{ticket_id}/comments")

    assert detail_response.status_code == 200
    assert detail_response.json()["status"] == "IN_PROGRESS"
    assert comments_response.status_code == 200
    assert len(comments_response.json()) == 1
    assert comments_response.json()[0]["body"] == "Workflow is ready for review."

