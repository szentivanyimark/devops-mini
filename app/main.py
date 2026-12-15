"""Feladatlista mini alkalmazás (Flask REST API).

Az üzleti logika szándékosan egyszerű: feladatok létrehozása, listázása,
késznek jelölése és törlése. A hangsúly a CI/CD folyamaton van.
"""
import os
from flask import Flask, jsonify, request, abort

VERSION = os.getenv("APP_VERSION", "dev")


def create_app():
    app = Flask(__name__)
    tasks = {}
    counter = {"next": 1}

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=VERSION)

    @app.get("/")
    def index():
        return jsonify(app="Feladatlista", version=VERSION,
                       endpoints=["/health", "/tasks"])

    @app.get("/tasks")
    def list_tasks():
        return jsonify(list(tasks.values()))

    @app.post("/tasks")
    def add_task():
        data = request.get_json(silent=True) or {}
        title = str(data.get("title", "")).strip()
        if not title:
            abort(400, description="A 'title' mező kötelező.")
        task = {"id": counter["next"], "title": title, "done": False}
        tasks[task["id"]] = task
        counter["next"] += 1
        return jsonify(task), 201

    @app.post("/tasks/<int:task_id>/done")
    def complete_task(task_id):
        task = tasks.get(task_id)
        if task is None:
            abort(404, description="Nincs ilyen feladat.")
        task["done"] = True
        return jsonify(task)

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id):
        if tasks.pop(task_id, None) is None:
            abort(404, description="Nincs ilyen feladat.")
        return "", 204

    @app.errorhandler(400)
    @app.errorhandler(404)
    def handle_error(err):
        return jsonify(error=err.description), err.code

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
