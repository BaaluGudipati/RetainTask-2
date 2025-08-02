import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_shorten_url(client):
    response = client.post('/api/shorten', json={'url': 'https://www.example.com'})
    assert response.status_code == 201
    data = response.get_json()
    assert 'short_code' in data
    assert 'short_url' in data

def test_invalid_url(client):
    response = client.post('/api/shorten', json={'url': 'invalid-url'})
    assert response.status_code == 400

def test_redirect_and_stats(client):
    response = client.post('/api/shorten', json={'url': 'https://www.example.com'})
    data = response.get_json()
    short_code = data['short_code']

    response = client.get(f'/{short_code}', follow_redirects=False)
    assert response.status_code == 302

    response = client.get(f'/api/stats/{short_code}')
    data = response.get_json()
    assert data['url'] == 'https://www.example.com'
    assert data['clicks'] == 1

def test_nonexistent_short_code(client):
    response = client.get('/api/stats/nonexist')
    assert response.status_code == 404