def get_token(client):
    resp = client.post("/login", data={
        "username": "user", "password": "password"
    })
    return resp.json()["access_token"]

def test_calculate_success(client):
    token = get_token(client)
    response = client.post("/calculate",
        headers={"Authorization": f"Bearer {token}"},
        json={"operation": "pow", "number": 2, "exponent": 3}
    )
    assert response.status_code == 200
    assert response.json()["result"] == 8

def test_calculate_no_auth(client):
    response = client.post("/calculate", json={"operation": "pow", "number": 2, "exponent": 3})
    assert response.status_code == 401
