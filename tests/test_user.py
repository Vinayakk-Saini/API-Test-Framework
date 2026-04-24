import sys
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils.validators import validate_json_schema


USER_RESPONSE = {
    "data": {
        "id": 2,
        "email": "janet.weaver@reqres.in",
        "first_name": "Janet",
        "last_name": "Weaver",
        "avatar": "https://reqres.in/img/faces/2-image.jpg"
    },
    "support": {
        "url": "https://contentcaddy.io?utm_source=reqres&utm_medium=json&utm_campaign=referral",
        "text": "Tired of writing endless social media content? Let Content Caddy generate it for you."
    }
}


def test_get_user(api_client):
    api_client.session.request = Mock(return_value=Mock(status_code=200, json=lambda: USER_RESPONSE))

    response = api_client.get("/users/2")

    assert response.status_code == 200
    assert response.json()["data"]["id"] == 2
    api_client.session.request.assert_called_once_with(
        "GET",
        "https://reqres.in/api/users/2",
        timeout=10
    )


def test_user_response_matches_schema():
    validate_json_schema(USER_RESPONSE, "user_schema.json")
