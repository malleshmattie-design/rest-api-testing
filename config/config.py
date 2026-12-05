
# Base configuration for REST API tests

BASE_URL = "https://jsonplaceholder.typicode.com"

ENDPOINTS = {
    "users":    f"{BASE_URL}/users",
    "posts":    f"{BASE_URL}/posts",
    "comments": f"{BASE_URL}/comments",
    "todos":    f"{BASE_URL}/todos",
}

HEADERS = {
    "Content-Type": "application/json",
    "Accept":        "application/json",
}

TIMEOUT = 10        # seconds
MAX_RESPONSE_TIME = 3.0   # seconds

---
