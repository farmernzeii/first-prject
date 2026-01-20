# Calculator Backend

A simple REST API backend for a calculator application.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python calculator_backend.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### POST /calculate
Perform arithmetic operations.

**Request Body:**
```json
{
    "operation": "add",
    "a": 10,
    "b": 5
}
```

**Supported Operations:**
- `add` or `+` - Addition
- `subtract` or `-` - Subtraction
- `multiply` or `*` - Multiplication
- `divide` or `/` - Division

**Response:**
```json
{
    "result": 15,
    "operation": "add",
    "a": 10,
    "b": 5
}
```

### GET /health
Health check endpoint.

### GET /
API information and usage guide.

## Example Usage

Using curl:
```bash
curl -X POST http://localhost:5000/calculate \
  -H "Content-Type: application/json" \
  -d '{"operation": "add", "a": 10, "b": 5}'
```

Using Python requests:
```python
import requests

response = requests.post('http://localhost:5000/calculate', json={
    'operation': 'multiply',
    'a': 6,
    'b': 7
})
print(response.json())  # {"result": 42, ...}
```
