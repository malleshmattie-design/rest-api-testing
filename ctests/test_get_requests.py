---

import pytest
import requests
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.config import ENDPOINTS, HEADERS, TIMEOUT, MAX_RESPONSE_TIME


def test_get_all_users():
    response = requests.get(ENDPOINTS["users"], headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_single_user():
    response = requests.get(f"{ENDPOINTS['users']}/1", headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data
    assert "phone" in data

def test_get_all_posts():
    response = requests.get(ENDPOINTS["posts"], headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 100

def test_get_post_by_id():
    response = requests.get(f"{ENDPOINTS['posts']}/1", headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "title" in data
    assert "body" in data
    assert "userId" in data

def test_get_comments_for_post():
    response = requests.get(f"{ENDPOINTS['posts']}/1/comments", headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_todos():
    response = requests.get(ENDPOINTS["todos"], headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_invalid_user():
    response = requests.get(f"{ENDPOINTS['users']}/99999", headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 404

def test_response_time_users():
    response = requests.get(ENDPOINTS["users"], headers=HEADERS, timeout=TIMEOUT)
    assert response.elapsed.total_seconds() < MAX_RESPONSE_TIME, \
        f"Response too slow: {response.elapsed.total_seconds()}s"

def test_response_content_type():
    response = requests.get(ENDPOINTS["posts"], headers=HEADERS, timeout=TIMEOUT)
    assert "application/json" in response.headers["Content-Type"]

---
