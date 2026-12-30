from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>DevOps Demo Application</title>
        <style>
          body { font-family: Arial, sans-serif; margin: 0; background: #f3f6fb; color: #172033; }
          main { max-width: 760px; margin: 10vh auto; padding: 36px; background: white; border-radius: 16px; box-shadow: 0 12px 36px #1c315015; }
          h1 { margin-top: 0; color: #2457a7; }
          .status { display: inline-block; padding: 8px 12px; border-radius: 20px; background: #e6f7ed; color: #176b3a; font-weight: bold; }
          a { color: #2457a7; }
        </style>
      </head>
      <body>
        <main>
          <h1>Python DevOps Demo</h1>
          <p class="status">Application is running</p>
          <p>This sample Flask application is packaged with Docker and checked by GitHub Actions.</p>
          <p>Health endpoint: <a href="/health">/health</a></p>
          <p>API endpoint: <a href="/api/status">/api/status</a></p>
        </main>
      </body>
    </html>
    """


@app.get("/health")
def health():
    return jsonify(status="healthy"), 200


@app.get("/api/status")
def status():
    return jsonify(
        application="Python DevOps Demo",
        status="running",
        environment="container-ready"
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
