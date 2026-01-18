from flask import Flask, render_template, request, jsonify
from waf import inspect_request

app = Flask(__name__)

stats = {
    "allowed": 0,
    "blocked": 0,
    "logs": []
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/inspect", methods=["POST"])
def inspect():
    data = request.get_json()
    payload = data.get("payload", "")

    decision, alerts = inspect_request(payload)

    if decision == "BLOCK":
        stats["blocked"] += 1
    else:
        stats["allowed"] += 1

    stats["logs"].insert(0, {
        "payload": payload,
        "decision": decision,
        "alerts": ", ".join(alerts) if alerts else "None"
    })

    return jsonify(stats)

if __name__ == "__main__":
    app.run(debug=True)
