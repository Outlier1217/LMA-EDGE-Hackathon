from flask import Flask, render_template, request, redirect, url_for, session
from services.extractor import extract_text
from services.kaggle_runner import run_kaggle_inference
import os

app = Flask(__name__)
app.secret_key = "lma_hackathon_secret_key"  # VPS ke liye enough

# 🔐 Hardcoded credentials (hackathon-safe)
LOGIN_USERNAME = "LMA_Hackathon"
LOGIN_PASSWORD = "LMA_Hackathon1494"


# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == LOGIN_USERNAME and password == LOGIN_PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("home"))
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------- PROTECTED HOME ----------
@app.route("/")
def home():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("index.html")


# ---------- PROTECTED ANALYZE ----------
@app.route("/analyze", methods=["POST"])
def analyze():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    # ✅ FIX: HTML me name="file" hai
    if "file" not in request.files:
        return "No file uploaded. Please upload a document."

    file = request.files["file"]

    if file.filename == "":
        return "Empty file selected. Please upload a valid document."

    text = extract_text(file)

    result = run_kaggle_inference(text)

    return render_template(
        "result.html",
        summary=result["executive_summary"],
        analysis=result["credit_committee_analysis"]
    )



if __name__ == "__main__":
    app.run(debug=True)
