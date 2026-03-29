"""
Tapestry — Flask backend for a Loom-style web recorder.
Serves the site; recording happens in the browser (MediaRecorder API).
"""
from flask import Flask, render_template

app = Flask(__name__)

# Port 8080: avoids macOS AirPlay on 5000; clearer than bare 127.0.0.1 (port 80).
PORT = 8080


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/studio")
def studio():
    return render_template("studio.html")


if __name__ == "__main__":
    url = f"http://127.0.0.1:{PORT}"
    print(f"\n{'=' * 56}\n  TAPESTRY\n  Open this exact URL in your browser:\n  {url}\n  Studio: {url}/studio\n{'=' * 56}\n")
    app.run(debug=True, host="127.0.0.1", port=PORT, threaded=True)
