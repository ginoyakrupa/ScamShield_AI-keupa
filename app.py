"""ScamShield: website + API. Run: python app.py"""
from flask import Flask, jsonify, request
from detector import check, ACCURACY

app = Flask(__name__)


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/info")
def info():
    return jsonify(accuracy=round(ACCURACY * 100))


@app.post("/check")
def check_url():
    url = str((request.get_json(silent=True) or {}).get("url", "")).strip()
    try:
        if not url or " " in url or "." not in url or len(url) > 4000:
            raise ValueError
        return jsonify(check(url))
    except ValueError:
        return jsonify(error="Sachu URL nakho, jem ke amazon.in"), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
