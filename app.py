from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello Azure CI/CD!</h1>
    <p>Python Flask application is running.</p>
    """

@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Azure",
        "status": "running"
    })
