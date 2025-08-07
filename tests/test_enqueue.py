def get_token(client):
    response = client.post("/login", data={
        "username": "user",
        "password": "password"
    })
    return response.json()["access_token"]


def test_enqueue_valid(client):
    token = get_token(client)
    response = client.post("/enqueue",
        headers={"Authorization": f"Bearer {token}"},
        json={"operation": "fibonacci", "number": 6}
    )
    assert response.status_code == 200
    assert "message" in response.json()

def test_enqueue_no_token(client):
    response = client.post("/enqueue", json={"operation": "fibonacci", "number": 6})
    assert response.status_code == 401
