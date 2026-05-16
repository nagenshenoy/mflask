"""MF Analysis Dashboard - Flask backend.

Serves the dashboard UI and proxies the public mfapi.in endpoints so the
frontend doesn't depend on third-party CORS proxies.
"""
from __future__ import annotations

import os
from functools import lru_cache

import requests
from flask import Flask, Response, jsonify, render_template, request

UPSTREAM = "https://api.mfapi.in"
TIMEOUT = 15

app = Flask(__name__, template_folder="templates", static_folder="static")


def _proxy(path: str, params: dict | None = None) -> Response:
    try:
        r = requests.get(f"{UPSTREAM}/{path}", params=params, timeout=TIMEOUT)
    except requests.RequestException as exc:
        return jsonify({"error": "upstream_unreachable", "detail": str(exc)}), 502
    resp = Response(r.content, status=r.status_code,
                    content_type=r.headers.get("Content-Type", "application/json"))
    resp.headers["Cache-Control"] = "public, max-age=300"
    return resp


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/healthz")
def healthz():
    return {"ok": True}


@app.route("/api/mf/search")
def mf_search():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify([])
    return _proxy("mf/search", {"q": q})


@app.route("/api/mf/<scheme_code>")
def mf_scheme(scheme_code: str):
    if not scheme_code.isdigit():
        return jsonify({"error": "invalid_scheme_code"}), 400
    return _proxy(f"mf/{scheme_code}")


@app.route("/api/mf/<scheme_code>/latest")
def mf_latest(scheme_code: str):
    if not scheme_code.isdigit():
        return jsonify({"error": "invalid_scheme_code"}), 400
    return _proxy(f"mf/{scheme_code}/latest")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
