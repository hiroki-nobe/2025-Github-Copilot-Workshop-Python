# テスト: 設定エンドポイント

import pytest
from app.settings import app
from app.models import db, User

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            user = User(name="Test User", work_duration=25, break_duration=5)
            db.session.add(user)
            db.session.commit()
        yield client

def test_get_settings(client):
    response = client.get('/api/settings')
    assert response.status_code == 200
    assert response.json == {
        "work_duration": 25,
        "break_duration": 5
    }

def test_post_settings(client):
    new_settings = {
        "work_duration": 30,
        "break_duration": 10
    }
    response = client.post('/api/settings', json=new_settings)
    assert response.status_code == 200
    assert response.json["settings"] == new_settings
