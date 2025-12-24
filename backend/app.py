from flask import Flask, request, jsonify
from auth import authenticate
from security import rate_limit

app = Flask(__name__)

@app.before_request
def protect():
    rate_limit(request.remote_addr)

@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    return authenticate(data["username"], data["password"])

@app.route("/api/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
