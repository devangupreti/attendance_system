from flask import Flask, render_template, request, redirect
import json
import os

DB_PATH = "face_db.json"
LOG_PATH = "attendance.csv"

app = Flask(__name__)

def load_db():
    if not os.path.exists(DB_PATH):
        return {"names": [], "embeddings": []}
    with open(DB_PATH) as f:
        return json.load(f)

def save_db(data):
    with open(DB_PATH, "w") as f:
        json.dump(data, f)

@app.route("/")
def home():
    return redirect("/db")

@app.route("/db")
def view_db():
    db = load_db()
    return render_template("db.html", names=db["names"])

@app.route("/delete/<int:idx>")
def delete_face(idx):
    db = load_db()
    if 0 <= idx < len(db["names"]):
        db["names"].pop(idx)
        db["embeddings"].pop(idx)
        save_db(db)
    return redirect("/db")

@app.route("/logs")
def view_logs():
    if not os.path.exists(LOG_PATH):
        logs = []
    else:
        with open(LOG_PATH) as f:
            logs = f.read().splitlines()
    return "<pre>" + "\n".join(logs) + "</pre>"

if __name__ == "__main__":
    app.run(debug=True)
