"""Flask adapter for the pure handler (R27-T007, Day 26).

Written only after the pure tests in test_handler.py passed. The route does no
logic of its own: it passes the raw body to handle_add() and turns the
(status, payload) result into a JSON response, the same way the lesson's
routes return a page.

    pip install flask
    python3 flask_app.py      # then POST {"a": 2, "b": 3} to /add
"""

import os

from example import handle_add


def create_app():
    from flask import Flask, jsonify, request  # imported here so the pure code never needs Flask

    app = Flask(__name__)

    @app.route("/add", methods=["POST"])
    def add():
        status, payload = handle_add(request.get_data(as_text=True))
        return jsonify(payload), status

    return app


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    create_app().run(debug=True, port=port)
