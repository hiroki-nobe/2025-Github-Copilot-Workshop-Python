# タイマーAPIのテスト

import pytest
from app.timer import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_start_timer(client):
    response = client.post('/api/start', json={"duration": 120})
    assert response.status_code == 200
    assert response.json["message"] == "Timer started."
    assert response.json["duration"] == 120

def test_stop_timer(client):
    client.post('/api/start', json={"duration": 120})
    response = client.post('/api/stop')
    assert response.status_code == 200
    assert "remaining_time" in response.json

def test_reset_timer(client):
    client.post('/api/start', json={"duration": 120})
    response = client.post('/api/reset')
    assert response.status_code == 200
    assert response.json["message"] == "Timer reset."
