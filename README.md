
# REST API Testing

A structured collection of REST API test cases built with Python Requests library —
covering GET, POST, PUT, PATCH and DELETE operations with full response validation.

## 📁 Repository Structure

rest-api-testing/
├── tests/
│   ├── test_get_requests.py
│   ├── test_post_requests.py
│   └── test_response_validation.py
├── config/
│   └── config.py
└── README.md

## 🛠️ Tech Stack
- Python 3.x
- PyTest
- Requests library
- JSON validation

## ✅ Test Scenarios Covered
- GET, POST, PUT, PATCH, DELETE request validation
- Status code assertions
- Response body and JSON key validation
- Response time performance checks
- Negative and boundary test cases

## ▶️ How to Run
```bash
pip install pytest requests
pytest tests/ -v

👤 Author

Mallesh H R – Technical Lead, Infra & Automation Testing
📧 malleshmattie@gmail.com
🔗 LinkedIn
