from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("o_mnie.html")

@app.route("/kontakt")
def kontakt():
    return render_template("kontakt.html")