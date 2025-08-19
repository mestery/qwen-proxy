#!/usr/bin/env python3
#
# Copyright (c) 2025 Kyle Mestery
#
from flask import Flask, request, jsonify, Response
import requests

app = Flask(__name__)

LLAMA_SERVER = "http://127.0.0.1:8012/v1"  # llama-server actual endpoint

@app.route("/v1/<path:endpoint>", methods=["POST", "GET"])
def proxy(endpoint):
    data = request.get_json(force=True, silent=True) or {}
    opts = data.setdefault("options", {})
    opts["n_keep"] = 1024

    resp = requests.request(
        method=request.method,
        url=f"{LLAMA_SERVER}/{endpoint}",
        headers={k: v for k, v in request.headers if k.lower() != "host"},
        json=data,
        stream=True,
    )

    # Preserve streaming if needed
    def generate():
        for chunk in resp.iter_content(chunk_size=None):
            if chunk:
                yield chunk

    return Response(generate(), status=resp.status_code, headers=dict(resp.headers))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8081)

