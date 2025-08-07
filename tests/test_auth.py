def test_login_success(client):
    response = client.post("/login", data={
        "username": "user",
        "password": "password"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_fail(client):
    response = client.post("/login", data={
        "username": "a",
        "password": "b"
    })
    assert response.status_code == 400
