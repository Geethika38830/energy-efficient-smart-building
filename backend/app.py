from flask import Flask, render_template, request
import os
import sys

# Path setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
sys.path.append(PROJECT_ROOT)

from automation.control_logic import control_system

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        temp = int(request.form["temp"])
        co2 = int(request.form["co2"])

        # ✅ SCORE-BASED OCCUPANCY LOGIC (STABLE)
        score = 0
        if co2 >= 700:
            score += 1
        if temp >= 26:
            score += 1

        if score >= 2:
            occ = 1
        else:
            occ = 0

        result = control_system(occ)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
