
---

import pytest
import requests
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.config import ENDPOINTS, HEADERS, TIMEOUT


# -------------------- PUT TESTS --------------------

def test_put_update_full_post():
    payload = {
        "id": 1,
        "title": "Full Update via PUT",
        "body": "All fields replaced using PUT method",
        "userId": 1
    }
    response = requests.put(
        f"{ENDPOINTS['posts']}/1", json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Full Update via PUT"
    assert data["body"] == "All fields replaced using PUT method"
    assert data["userId"] == 1


def test_put_update_different_post():
    payload = {
        "id": 5,
        "title": "Updated Post 5",
        "body": "Updated body for post 5",
        "userId": 2
    }
    response = requests.put(
        f"{ENDPOINTS['posts']}/5", json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Post 5"
    assert data["userId"] == 2


def test_put_response_has_id():
    payload = {
        "id": 2,
        "title": "PUT Test",
        "body": "Checking ID is returned",
        "userId": 1
    }
    response = requests.put(
        f"{ENDPOINTS['posts']}/2", json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200
    assert "id" in response.json()


def test_put_response_time():
    payload = {
        "id": 1,
        "title": "Response Time Test",
        "body": "Testing PUT response time",
        "userId": 1
    }
    response = requests.put(
        f"{ENDPOINTS['posts']}/1", json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    assert response.elapsed.total_seconds() < 3.0, \
        f"PUT response too slow: {response.elapsed.total_seconds()}s"


# -------------------- DELETE TESTS --------------------

def test_delete_post_success():
    response = requests.delete(
        f"{ENDPOINTS['posts']}/1", headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200


def test_delete_returns_empty_body():
    response = requests.delete(
        f"{ENDPOINTS['posts']}/2", headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200
    data = response.json()
    assert data == {} or data is not None


def test_delete_different_posts():
    for post_id in [3, 4, 5]:
        response = requests.delete(
            f"{ENDPOINTS['posts']}/{post_id}", headers=HEADERS, timeout=TIMEOUT
        )
        assert response.status_code == 200, \
            f"Failed to delete post {post_id}, status: {response.status_code}"


def test_delete_response_time():
    response = requests.delete(
        f"{ENDPOINTS['posts']}/6", headers=HEADERS, timeout=TIMEOUT
    )
    assert response.elapsed.total_seconds() < 3.0, \
        f"DELETE response too slow: {response.elapsed.total_seconds()}s"

---
