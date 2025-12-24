import hashlib, jwt, datetime, os
from flask import jsonify
from database import get_user

SECRET_KEY = "temp-secret"

def authenticate(username, password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    user = get_user(username, hashed)

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    token = jwt.encode({
        "user": username,
        "role": user[0],
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=15)
    }, SECRET_KEY, algorithm="HS256")

    return jsonify({"token": token})
