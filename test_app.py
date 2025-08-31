# test_app.py

import pytest
from app import app # Assuming your Flask app is in a file named app.py

@pytest.fixture
def client():
    # Set up the test client
    with app.test_client() as client:
        yield client

def test_home_page_status(client):
    # Make a GET request to the homepage
    response = client.get('/')
    # Assert that the status code is 200 (OK)
    assert response.status_code == 200
    # Assert that the content of the page is correct
    assert b"Welcome to the Homepage!" in response.data

def test_about_page_status(client):
    # Make a GET request to the about page
    response = client.get('/about')
    # Assert that the status code is 200 (OK)
    assert response.status_code == 200
    # Assert that the content is correct
    assert b"This is the About Us page." in response.data

def test_user_profile_page(client):
    # Test a route with a dynamic variable
    response = client.get('/user/Alice')
    assert response.status_code == 200
    assert b"Hello, Alice!" in response.data