from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_signup_adds_participant_to_activity():
    # Arrange
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"

    response = client.get("/activities")
    assert response.status_code == 200

    activity = response.json()[activity_name]
    assert email not in activity["participants"]

    # Act
    signup_response = client.post(
        f"/activities/{activity_name}/signup?email={email}"
    )

    # Assert
    assert signup_response.status_code == 200
    assert signup_response.json()["message"] == f"Signed up {email} for {activity_name}"

    updated_activity = client.get("/activities").json()[activity_name]
    assert email in updated_activity["participants"]
