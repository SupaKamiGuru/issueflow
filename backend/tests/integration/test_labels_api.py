from __future__ import annotations


def test_create_label_endpoint(client) -> None:
    response = client.post(
        "/labels",
        json={"name": "bug", "color": "#ff0000"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "bug"
    assert data["color"] == "#ff0000"
    assert data["id"]


def test_get_labels_endpoint(client) -> None:
    created_response = client.post(
        "/labels",
        json={"name": "feature", "color": "#00ff00"},
    )
    label_id = created_response.json()["id"]

    response = client.get("/labels")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == label_id
    assert data[0]["name"] == "feature"
