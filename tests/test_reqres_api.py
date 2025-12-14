
import responses
import requests

BASE_URL = "https://reqres.in/api"

@responses.activate
def test_get_single_user_success():
    responses.add(
        responses.GET,
        f"{BASE_URL}/users/2",
        json={"data": {"id": 2, "first_name": "Janet"}},
        status=200
    )

    r = requests.get(f"{BASE_URL}/users/2")
    assert r.status_code == 200
    assert r.json()["data"]["id"] == 2


@responses.activate
def test_create_user():
    responses.add(
        responses.POST,
        f"{BASE_URL}/users",
        json={"name": "Ushaks", "job": "QA Engineer"},
        status=201
    )

    payload = {"name": "Ushaks", "job": "QA Engineer"}
    r = requests.post(f"{BASE_URL}/users", json=payload)
    assert r.status_code == 201
    assert r.json()["job"] == "QA Engineer"


@responses.activate
def test_update_user():
    responses.add(
        responses.PUT,
        f"{BASE_URL}/users/2",
        json={"name": "Ushaks", "job": "Senior QA"},
        status=200
    )

    payload = {"name": "Ushaks", "job": "Senior QA"}
    r = requests.put(f"{BASE_URL}/users/2", json=payload)
    assert r.status_code == 200
    assert r.json()["job"] == "Senior QA"


@responses.activate
def test_delete_user():
    responses.add(
        responses.DELETE,
        f"{BASE_URL}/users/2",
        status=204
    )

    r = requests.delete(f"{BASE_URL}/users/2")
    assert r.status_code == 204
