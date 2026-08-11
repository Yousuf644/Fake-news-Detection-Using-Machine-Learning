import os
import logging
from pathlib import Path

from flask import Flask, jsonify, make_response, request, send_from_directory
from pipeline import run_pipeline, PipelineConfig
from flask import Flask
app = Flask(__name__)

app = Flask(__name__, static_folder=str(Path(__file__).resolve().parent), static_url_path="")
logging.basicConfig(level=logging.INFO)
BASE_DIR = Path(__file__).resolve().parent


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

# Manual CORS setup to avoid needing flask-cors package
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/verify', methods=['GET', 'POST', 'OPTIONS'])
def verify_claim():
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        return make_response()

    if request.method == 'GET':
        return jsonify({
            "message": "Send a POST request to /verify with JSON body {'claim': '...'}.",
            "example": {"claim": "Your claim here"}
        }), 200
        
    data = request.get_json()
    if not data or 'claim' not in data:
        return jsonify({"error": "Missing 'claim' in request body."}), 400
        
    claim = data['claim']
    app.logger.info(f"Received claim for verification: {claim}")
    
    try:
        # Run the existing NLP pipeline
        # You can adjust max_articles in the config if you want it to be faster or more thorough
        config = PipelineConfig(max_articles=5, debug_print=True)
        result = run_pipeline(claim, config)
        
        return jsonify(result), 200
        
    except Exception as e:
        app.logger.error(f"Error processing claim: {str(e)}", exc_info=True)
        return jsonify({"error": "An internal error occurred during verification."}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
