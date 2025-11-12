from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify(message="Hello from Flask in Docker!"), 200

@app.route("/echo", methods=["POST"])
def echo():
    data = request.json or {}
    return jsonify(echo=data), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
