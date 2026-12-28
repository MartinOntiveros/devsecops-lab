import subprocess
import yaml
from flask import Flask, request

app = Flask(__name__)
AWS_KEY = "AKIAIOSFODNN7GFAMPLE"

@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    return subprocess.check_output("ping -c 1 " + host, shell=True)

@app.route("/config", methods=["POST"])
def config():
    return str(yaml.load(request.data))

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
