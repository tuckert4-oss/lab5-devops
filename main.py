
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def homepage():
    return """
    <html>
        <head>
            <title>Lab 5 DevOps Project</title>
        </head>
        <body>
            <h1>Welcome to Lab 5!</h1>
            <p>This application was built and deployed using a CI/CD pipeline.</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
