"""
Requirement 2 starter application.

Two endpoints, three environment variables. Deliberately minimal: the
assessment is about how you package, harden and roll this out, not about
what it does.

You may replace this with an equivalent service in any language, provided it
keeps GET / and GET /healthz.
"""
import os

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    """Report the injected configuration. Never returns the secret itself."""
    return jsonify(
        service=os.environ.get("APP_NAME", "unknown"),
        tier=os.environ.get("APP_TIER", "unset"),
        version=os.environ.get("APP_VERSION", "dev"),
        # Presence only - proving the secret arrived without disclosing it.
        secret_loaded=bool(os.environ.get("DB_PASSWORD")),
    )


@app.get("/healthz")
def healthz():
    """Readiness and liveness target. Must stay cheap and dependency-free."""
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    # Development only. In the container, gunicorn serves this app.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
