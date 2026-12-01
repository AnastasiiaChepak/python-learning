import requests
import pytest
import time

@pytest.mark.parametrize(
    "name",
    ["Anastasiia", "Olena", "Anna", "Maria"],
)
def test_get_request_returns_success(name):
    url = f"https://httpbin.org/get?name={name}"
    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()
    assert data["args"]["name"] == name
    assert data["url"] == url

start_time = time.time()

response = requests.get("https://httpbin.org/get")

end_time = time.time()

response_time = end_time - start_time

assert response_time < 5

def test_get_request_returns_json():
    response = requests.get("https://httpbin.org/get")
    assert response.elapsed.total_seconds() < 5
    data = response.json()
    assert isinstance(data, dict)
    assert isinstance(data["args"], dict)
    assert isinstance(data["headers"], dict)
    assert isinstance(data["url"], str)
    assert "Host" in data["headers"]
    assert "User-Agent" in data["headers"]
    assert "Accept" in data["headers"]
    assert isinstance(data, dict)
    assert "url" in data
    assert response.headers["Content-Type"] == "application/json"
    assert "url" in data
    assert isinstance(data, dict)
    assert data["url"] == "https://httpbin.org/get"
    assert response.elapsed.total_seconds() < 5
    assert data["headers"]["Host"] == "httpbin.org"
    assert response.headers["Content-Type"].startswith("application/json")

def test_post_request():
    payload = {"name": "Anastasiia", "role": "QA", "age": 26}

    response = requests.post(
        "https://httpbin.org/post",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()
    assert data["json"] == payload
    assert isinstance(data["json"]["name"], str)
    assert "role" in data["json"]
    assert isinstance(data["json"]["role"], str)
    required_fields = ["name", "role"]
    for field in required_fields:
        assert field in data["json"]
    assert data["json"]["name"] == "Anastasiia"
    assert data["json"]["role"] == "QA"
    age = data["json"].get("age")
    assert type(age) is int

    expected_types = {
        "name": str,
        "role": str,
        "age": int
        }
    for field, expected_type in expected_types.items():
        assert isinstance(data["json"][field], expected_type)

def test_post_request_with_invalid_data():
    payload = {"invalid_field": "wrong_value"}

    response = requests.post(
        "https://httpbin.org/post",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()
    assert data["json"] == payload
    assert "invalid_field" in data["json"]
    assert data["json"]["invalid_field"] == "wrong_value"

def test_user_exists_in_list():
    data = {"users": ["Anna", "Olena"]}
    assert "Anna" in data["users"]
    assert "Maria" not in data["users"]
    assert len(data["users"]) == 2

def test_get_request_without_name():
    response = requests.get("https://httpbin.org/get")

    assert response.status_code == 200

    data = response.json()
    assert "args" in data
    assert isinstance(data["args"], dict)
    assert "name" not in data["args"]
    assert data["args"].get("age") is None



@pytest.mark.parametrize(
    "name, role",
    [
        ("Anastasiia", "QA"),
        ("Olena", "Developer"),
        ("Sofia", "Tester"),
    ],
)
def test_user_data(name, role):
    response = requests.get(
        "https://httpbin.org/get",
        params={"name": name, "role": role},
    )

    assert response.status_code == 200

    data = response.json()
    assert data["args"]["name"] == name
    assert data["args"]["role"] == role

def test_user_data_from_conftest(user_data):
    assert user_data["name"] == "Anastasiia"
    assert user_data["role"] == "QA"
    assert user_data["age"] == 26







