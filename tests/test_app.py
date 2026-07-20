import pytest
from fastapi.testclient import TestClient

from src.app import app, activities


@pytest.fixture(autouse=True)
def reset_activities():
    original = {
        name: {
            key: (list(value) if isinstance(value, list) else value)
            for key, value in details.items()
        }
        for name, details in activities.items()
    }
    yield
    activities.clear()
    for name, details in original.items():
        activities[name] = details


def test_unregister_participant_removes_email_from_activity():
    client = TestClient(app)

    response = client.delete("/activities/Chess Club/participants/michael@mergington.edu")

    assert response.status_code == 200
    assert "michael@mergington.edu" not in activities["Chess Club"]["participants"]
    assert response.json()["message"] == "Removed michael@mergington.edu from Chess Club"
