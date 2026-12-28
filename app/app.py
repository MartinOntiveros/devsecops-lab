import os
import re
import subprocess
import yaml
from flask import Flask, request

app = Flask(__name__)
AWS_KEY = os.environ.get("AWS_KEY")

@app.route("/health")
def health():
    return "ok"

@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    if not re.fullmatch(r"[A-Za-z0-9.-]+", host):
        return "host invalido", 400
    return subprocess.check_output(["ping", "-c", "1", host])

@app.route("/config", methods=["POST"])
def config():
    return str(yaml.safe_load(request.data))

if __name__ == "__main__":
    app.run(host="0.0.0.0")  # nosemgrep: se publica en contenedor detras de un Service
