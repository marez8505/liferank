import os
from flask import Flask

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")


@app.route("/")
def index():
    return "LifeRank is alive."


if __name__ == "__main__":
    app.run(debug=True)
