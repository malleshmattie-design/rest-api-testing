---

import pytest
import requests
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from config.config import ENDPOINTS, HEADERS, TIMEOUT


def test_create_post():
    payload = {
        "title": "Automation Test Post",
        "body": "This post was created by an automated test script",
        "userId": 1
    }
    response = requests.post(ENDPOINTS["posts"], json=payload, headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Automation Test Post"
    assert data["userId"] == 1
    assert "id" in data


def test_create_post_missing_title():
    payload = {
        "body": "Post without a title",
        "userId": 1
    }
    response = requests.post(ENDPOINTS["posts"], json=payload, headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data


def test_update_post_put():
    payload = {
        "id": 1,
        "title": "Updated Full Post",
        "body": "This is the fully updated post body",
        "userId": 1
    }
    response = requests.put(
        f"{ENDPOINTS['posts']}/1", json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Full Post"


def test_update_post_patch():
    payload = {"title": "Partially Updated Title"}
    response = requests.patch(
        f"{ENDPOINTS['posts']}/1", json=payload, headers=HEADERS, timeout=TIMEOUT
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Partially Updated Title"


def test_delete_post():
    response = requests.delete(f"{ENDPOINTS['posts']}/1", headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 200


def test_create_post_empty_payload():
    response = requests.post(ENDPOINTS["posts"], json={}, headers=HEADERS, timeout=TIMEOUT)
    assert response.status_code == 201


def test_create_multiple_posts():
    posts = [
        {"title": f"Test Post {i}", "body": f"Body {i}", "userId": 1}
        for i in range(1, 4)
    ]
    for post in posts:
        response = requests.post(ENDPOINTS["posts"], json=post, headers=HEADERS, timeout=TIMEOUT)
        assert response.status_code == 201
        assert "id" in response.json()

---
