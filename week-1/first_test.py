import requests
import json

def test_get_posts():
    print("Testing GET request...")
    response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == 1
    assert 'title' in data
    print(f"✅ GET passed! Title: {data['title'][:40]}...")

def test_create_post():
    print("Testing POST request...")
    new_post = {
        'title': 'My Automation Post',
        'body': 'This is a test post from my script',
        'userId': 1
    }
    response = requests.post('https://jsonplaceholder.typicode.com/posts', json=new_post)
    assert response.status_code == 201
    data = response.json()
    assert data['title'] == 'My Automation Post'
    print(f"✅ POST passed! Created ID: {data['id']}")

if __name__ == "__main__":
    print("\n=== Running API Automation Tests ===\n")
    test_get_posts()
    test_create_post()
    print("\n🎉 All tests passed! Your automation is working.\n")
