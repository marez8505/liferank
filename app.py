import os
from flask import Flask

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")


def should_enable_debug() -> bool:
    """Return True only when FLASK_DEBUG explicitly enables debug mode."""
    return os.environ.get("FLASK_DEBUG", "0").strip().lower() in {"1", "true", "yes", "on"}


@app.route("/")
def index():
    return "LifeRank is alive."


def main() -> None:
    app.run(debug=should_enable_debug())


if __name__ == "__main__":
    main()
