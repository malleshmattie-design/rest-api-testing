---

import pytest
import requests
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.config import ENDPOINTS, HEADERS, TIMEOUT, MAX_RESPONSE_TIME


def test_response_status_200():
    response = requests.get(ENDPOINTS["users"], headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"


def test_response_is_json():
    response = requests.get(ENDPOINTS["posts"], headers=HEADERS, timeout=TIMEOUT)
    assert response.headers["Content-Type"] == "application/json; charset=utf-8"
    assert isinstance(response.json(), list)


def test_response_time_within_limit():
    response = requests.get(ENDPOINTS["posts"], headers=HEADERS, timeout=TIMEOUT)
    elapsed = response.elapsed.total_seconds()
    assert elapsed < MAX_RESPONSE_TIME, f"Response time {elapsed}s exceeded {MAX_RESPONSE_TIME}s"


def test_user_schema_validation():
    response = requests.get(f"{ENDPOINTS['users']}/1", headers=HEADERS, timeout=TIMEOUT)
    data = response.json()
    required_keys = ["id", "name", "username", "email", "phone", "website", "address", "company"]
    for key in required_keys:
        assert key in data, f"Missing key: {key}"


def test_post_schema_validation():
    response = requests.get(f"{ENDPOINTS['posts']}/1", headers=HEADERS, timeout=TIMEOUT)
    data = response.json()
    required_keys = ["id", "userId", "title", "body"]
    for key in required_keys:
        assert key in data, f"Missing key: {key}"


def test_response_data_types():
    response = requests.get(f"{ENDPOINTS['users']}/1", headers=HEADERS, timeout=TIMEOUT)
    data = response.json()
    assert isinstance(data["id"], int)
    assert isinstance(data["name"], str)
    assert isinstance(data["email"], str)


def test_email_format_in_users():
    response = requests.get(ENDPOINTS["users"], headers=HEADERS, timeout=TIMEOUT)
    users = response.json()
    for user in users:
        assert "@" in user["email"], f"Invalid email format for user: {user['name']}"


def test_all_posts_have_title():
    response = requests.get(ENDPOINTS["posts"], headers=HEADERS, timeout=TIMEOUT)
    posts = response.json()
    for post in posts:
        assert post["title"] != "", f"Post ID {post['id']} has empty title"


def test_todos_have_completed_field():
    response = requests.get(ENDPOINTS["todos"], headers=HEADERS, timeout=TIMEOUT)
    todos = response.json()
    for todo in todos:
        assert "completed" in todo
        assert isinstance(todo["completed"], bool)


def test_404_for_nonexistent_resource():
    response = requests.get(f"{ENDPOINTS['posts']}/99999", headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 404, f"Expected 404, got {response.status_code}"

---
