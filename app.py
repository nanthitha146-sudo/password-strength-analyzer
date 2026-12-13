from flask import Flask, render_template, request, jsonify
from analyzer import analyze_password

app = Flask(__name__)
app.json.sort_keys = False   # keep the checklist in our order


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    password = str(data.get("password", ""))[:128]
    # Privacy: the password is analysed and thrown away. Never print or save it.
    return jsonify(analyze_password(password))
@app.route("/awareness")
def awareness():
    return render_template("awareness.html")


@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

if __name__ == "__main__":
    app.run(debug=True)