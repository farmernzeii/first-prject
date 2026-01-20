from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

@app.route('/calculate', methods=['POST'])
def calculate():
    """
    Calculate endpoint that accepts JSON with operation and operands
    Example: {"operation": "add", "a": 5, "b": 3}
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        operation = data.get('operation', '').lower()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        
        if operation == 'add' or operation == '+':
            result = a + b
        elif operation == 'subtract' or operation == '-':
            result = a - b
        elif operation == 'multiply' or operation == '*':
            result = a * b
        elif operation == 'divide' or operation == '/':
            if b == 0:
                return jsonify({"error": "Division by zero is not allowed"}), 400
            result = a / b
        else:
            return jsonify({"error": f"Invalid operation: {operation}"}), 400
        
        return jsonify({
            "result": result,
            "operation": operation,
            "a": a,
            "b": b
        }), 200
        
    except ValueError:
        return jsonify({"error": "Invalid number format"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy"}), 200

@app.route('/', methods=['GET'])
def home():
    """Home endpoint with API information"""
    return jsonify({
        "message": "Calculator Backend API",
        "endpoints": {
            "POST /calculate": "Perform calculations",
            "GET /health": "Health check"
        },
        "usage": {
            "endpoint": "/calculate",
            "method": "POST",
            "body": {
                "operation": "add|subtract|multiply|divide (or +|-|*|/)",
                "a": "first number",
                "b": "second number"
            }
        }
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
