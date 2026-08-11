from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_unregister_participant_removes_email_from_activity():
    response = client.get("/activities")
    assert response.status_code == 200

    activity = response.json()["Chess Club"]
    assert "michael@mergington.edu" in activity["participants"]

    delete_response = client.delete(
        "/activities/Chess%20Club/participants/michael%40mergington.edu"
    )

    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Unregistered michael@mergington.edu from Chess Club"

    updated = client.get("/activities").json()["Chess Club"]
    assert "michael@mergington.edu" not in updated["participants"]
