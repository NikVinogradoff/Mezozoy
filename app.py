from flask import Flask, render_template, url_for
from werkzeug.utils import redirect

app = Flask(__name__)


@app.route("/")
def main():
    return redirect("/mezozoy")


@app.route("/mezozoy")
def mezozoy():
    return render_template("main.html", title="Мезозой")


@app.route("/trias")
def trias():
    return "trias"


@app.route("/yur")
def yur():
    return "yur"


@app.route("/mel")
def mel():
    return "mel"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
