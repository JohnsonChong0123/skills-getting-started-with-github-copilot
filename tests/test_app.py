from urllib.parse import quote

from fastapi.testclient import TestClient

from src import app as app_module


client = TestClient(app_module.app)


def test_root_redirect():
    response = client.get("/", allow_redirects=False)
    assert response.status_code in (307, 308)


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data


def test_signup_new_participant():
    email = "test@example.com"
    path = f"/activities/{quote('Chess Club')}/signup?email={quote(email)}"
    response = client.post(path)
    assert response.status_code == 200
    assert "Signed up" in response.json()["message"]


def test_signup_duplicate_participant():
    email = "duplicate@test.com"
    path = f"/activities/{quote('Chess Club')}/signup?email={quote(email)}"
    r1 = client.post(path)
    assert r1.status_code == 200
    r2 = client.post(path)
    assert r2.status_code == 400
    assert "already signed up" in r2.json().get("detail", "")


def test_signup_nonexistent_activity():
    email = "test2@example.com"
    path = f"/activities/{quote('Fake Club')}/signup?email={quote(email)}"
    r = client.post(path)
    assert r.status_code == 404


def test_remove_participant():
    email = "remove@test.com"
    signup = client.post(f"/activities/{quote('Programming Class')}/signup?email={quote(email)}")
    assert signup.status_code == 200
    r = client.delete(f"/activities/{quote('Programming Class')}/participants?email={quote(email)}")
    assert r.status_code == 200


def test_remove_nonexistent_participant():
    r = client.delete(f"/activities/{quote('Drama Club')}/participants?email={quote('notexist@test.com')}")
    assert r.status_code == 404
