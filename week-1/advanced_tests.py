"""
Advanced API Tests with Parameterization and Fixtures
Professional testing patterns for API automation
"""

import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# PARAMETERIZED TESTS - Test multiple inputs with one function
# ============================================================

@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_multiple_posts(post_id):
    """Test that posts 1-5 all return successfully"""
    print(f"\nTesting post ID: {post_id}")
    response = requests.get(f"{BASE_URL}/posts/{post_id}")
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == post_id
    assert 'title' in data
    assert 'body' in data

@pytest.mark.parametrize("user_id, expected_count", [
    (1, 10),
    (2, 10),
    (3, 10),
])
def test_user_posts_count(user_id, expected_count):
    """Test that each user has the expected number of posts"""
    print(f"\nChecking user {user_id}")
    response = requests.get(f"{BASE_URL}/posts", params={"userId": user_id})
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) == expected_count

# ============================================================
# FIXTURES - Setup and teardown patterns
# ============================================================

@pytest.fixture
def sample_post():
    """Fixture that provides a sample post for testing"""
    print("\n[SETUP] Creating sample post data")
    post_data = {
        'title': 'Fixture Test Post',
        'body': 'Created by a pytest fixture',
        'userId': 99
    }
    yield post_data
    print("\n[TEARDOWN] Cleaning up after fixture")

def test_create_from_fixture(sample_post):
    """Test using the fixture to get test data"""
    print(f"\nUsing fixture data: {sample_post['title']}")
    response = requests.post(f"{BASE_URL}/posts", json=sample_post)
    assert response.status_code == 201
    data = response.json()
    assert data['title'] == sample_post['title']

# ============================================================
# MARKERS - Group and filter tests
# ============================================================

@pytest.mark.slow
def test_large_data_response():
    """Test that the /posts endpoint returns many items"""
    print("\nTesting large response...")
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) > 50
    print(f"Received {len(posts)} posts")

@pytest.mark.smoke
@pytest.mark.critical
def test_api_is_alive():
    """Critical smoke test - API must be responsive"""
    print("\nSmoke test: checking API health")
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
