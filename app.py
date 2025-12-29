from flask import Flask, render_template
from pathlib import Path

app = Flask(__name__)

CONTENT_DIR = Path("content")

def read_md(name):
    path = CONTENT_DIR / name
    return path.read_text(encoding="utf-8") if path.exists() else ""

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html", content=read_md("about.md"))

@app.route("/projects")
def projects():
    return render_template("projects.html", content=read_md("projects.md"))

@app.route("/topics")
def topics():
    return render_template("topics.html", content=read_md("topics.md"))

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
