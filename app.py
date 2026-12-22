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
    return render_template("trias.html", title="Триасовый")


@app.route("/yur")
def yur():
    return render_template("yur.html", title="Юрский")


@app.route("/mel")
def mel():
    return render_template("mel.html", title="Меловой")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
