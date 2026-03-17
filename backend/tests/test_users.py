import pytest
from app import create_app
from app.extensions import db as _db


@pytest.fixture
def app():
    app = create_app('testing')
    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_token(client):
    client.post('/api/auth/register', json={
        'name': 'Test',
        'email': 'user@test.com',
        'password': 'password123'
    })
    res = client.post('/api/auth/login', json={
        'email': 'user@test.com',
        'password': 'password123'
    })
    return res.json['token']


def test_get_users(client, auth_token):
    res = client.get('/api/users/', headers={'Authorization': f'Bearer {auth_token}'})
    assert res.status_code == 200
    assert 'users' in res.json
