def test_health_success(client):
    response = client.get("/health")
    data = response.json()

    assert response.status_code == 200
    assert data["fastapi"] == "ok"
    assert isinstance(data["kafka_broker"], bool)
    assert isinstance(data["kafka_consumer"], bool)
    assert isinstance(data["sqlite_db"], bool)
    assert "pow" in data["operations"]
    assert "fibonacci" in data["operations"]
    assert "factorial" in data["operations"]
