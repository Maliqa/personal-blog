from flask import Flask, render_template
import json

app = Flask(__name__)

def load_articles():
    try:
        with open("storage.json", "r") as f:
            return json.load(f)
    except:
        return []

@app.route("/")
def home():
    articles = load_articles()
    return render_template("home.html", articles=articles)

if __name__ == "__main__":
    app.run(debug=True)
