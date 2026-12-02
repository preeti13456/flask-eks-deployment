'''
Tests for jwt flask app.
'''
import os
import pytest

SECRET = 'TestSecret'
os.environ.setdefault('JWT_SECRET', SECRET)

import main

EMAIL = 'wolf@thedoor.com'
PASSWORD = 'huff-puff'


@pytest.fixture
def client():
    main.APP.config['TESTING'] = True
    client = main.APP.test_client()
    yield client


def test_health(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.json == 'Healthy'


def test_auth(client):
    response = client.post('/auth', json={
        'email': EMAIL,
        'password': PASSWORD,
    })

    assert response.status_code == 200
    token = response.json['token']
    assert token is not None


def test_contents_requires_auth(client):
    response = client.get('/contents')
    assert response.status_code == 401


def test_contents_returns_token_data(client):
    auth_response = client.post('/auth', json={
        'email': EMAIL,
        'password': PASSWORD,
    })
    token = auth_response.json['token']

    response = client.get(
        '/contents',
        headers={'Authorization': f'Bearer {token}'},
    )

    assert response.status_code == 200
    assert response.json['email'] == EMAIL
