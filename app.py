from flask import Flask, render_template, request, jsonify, Response
from analyzer import analyze_password, generate_passphrase
from report import build_report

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
@app.route("/report", methods=["POST"])
def report():
    data = request.get_json(silent=True) or {}
    password = str(data.get("password", ""))[:128]
    result = analyze_password(password)
    pdf_bytes = build_report(result)
    return Response(
        pdf_bytes,
        mimetype="application/pdf",
        headers={"Content-Disposition": "attachment; filename=password_report.pdf"},
    )
@app.route("/generate")
def generate():
    return jsonify({"passphrase": generate_passphrase()})
if __name__ == "__main__":
    app.run(debug=True)