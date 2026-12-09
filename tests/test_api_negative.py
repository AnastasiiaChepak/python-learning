import requests
import pytest
from unittest.mock import Mock

@pytest.mark.parametrize(
    "status_code",
    [400, 404, 500],
)
def test_error_status_codes(status_code):
    response = requests.get(
        f"https://httpbin.org/status/{status_code}"
    )

    assert response.status_code == status_code
    assert response.status_code >= 400

def test_not_found_page():
    response = requests.get("https://httpbin.org/status/404")

    assert response.status_code == 404
    assert response.text == ""

def test_error_response_data():
    response_data = {
        "error": "Invalid password",
        "status": 400
    }

    assert isinstance(response_data, dict)
    assert "error" in response_data
    assert isinstance(response_data["error"], str)
    assert response_data["status"] == 400

def test_missing_required_fields():
    user_data = {
        "name": "Anastasiia",
        "role": "QA"
    }

    required_fields = ["name", "role", "email", "age"]

    missing_fields = []

    for field in required_fields:
        if field not in user_data:
            missing_fields.append(field)

    assert missing_fields == ["email", "age"]

def test_all_required_fields_present():
    user_data = {
        "name": "Anastasiia",
        "role": "QA",
        "email": "test@example.com",
        "age": 26
    }

    required_fields = ["name", "role", "email", "age"]

    missing_fields = []

    for field in required_fields:
        if field not in user_data:
            missing_fields.append(field)

    assert missing_fields == []

def test_age_has_wrong_type():
    user_data = {
        "name": "Anastasiia",
        "role": "QA",
        "age": "26"
    }

    assert isinstance(user_data["age"], str)
    assert not isinstance(user_data["age"], int)

def test_age_has_correct_type():
    user_data = {
        "name": "Anastasiia",
        "role": "QA",
        "age": 26
    }

    assert isinstance(user_data["age"], int)
    assert not isinstance(user_data["age"], str)

def test_json_response_for_404():
    response = requests.get("https://httpbin.org/anything/not-found")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)
    assert data["url"].endswith("/anything/not-found")

def test_error_json_structure():
    data = {
        "error": "User not found",
        "status": 404
    }

    assert isinstance(data, dict)
    assert isinstance(data["error"], str)
    assert data["status"] == 404

def test_real_404_response():
    response = requests.get("https://httpbin.org/status/404")

    assert response.status_code == 404
    assert response.ok is False
    assert response.text == ""

def test_connection_error():
    with pytest.raises(requests.exceptions.ConnectionError):
        requests.get("http://127.0.0.1:9999", timeout=1)


@pytest.mark.parametrize("timeout", [0.001, 0.01, 0.1])
def test_request_with_short_timeout(timeout, monkeypatch):
    mock_get = Mock(
        side_effect=requests.exceptions.Timeout
    )

    monkeypatch.setattr(requests, "get", mock_get)

    with pytest.raises(requests.exceptions.Timeout):
        requests.get(
            "https://httpbin.org/delay/3",
            timeout=timeout
        )

    mock_get.assert_called_once_with(
        "https://httpbin.org/delay/3",
        timeout=timeout
    )
