from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "FPAY API is LIVE 🚀"
    })

@app.route("/health")
def health():
    return "OK", 200
