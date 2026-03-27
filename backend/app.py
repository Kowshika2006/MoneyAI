from flask import Flask, request, jsonify
from flask_cors import CORS
from finance_logic import calculate_financials

app = Flask(__name__)
CORS(app)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    
    result = calculate_financials(data)
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)