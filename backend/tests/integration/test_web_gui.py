from __future__ import annotations


def test_web_gui_root_and_static_assets(client) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "IssueFlow" in response.text
    assert "/static/app.js" in response.text
    assert "/static/styles.css" in response.text

    for expected in [
        'id="user-form"',
        'id="project-form"',
        'id="ticket-form"',
        'id="status-form"',
        'id="comment-form"',
        'id="tickets-list"',
        'id="refresh-tickets"',
        'id="user-id"',
        'id="project-id"',
    ]:
        assert expected in response.text

    js_response = client.get("/static/app.js")
    assert js_response.status_code == 200
    assert "localStorage" in js_response.text

    css_response = client.get("/static/styles.css")
    assert css_response.status_code == 200
    assert ".card" in css_response.text
