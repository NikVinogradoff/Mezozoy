from flask import Flask, render_template, request, url_for
from werkzeug.utils import redirect, secure_filename

app = Flask(__name__)


@app.route("/")
def main():
    return redirect("/mezozoy")


@app.route("/mezozoy")
def mezozoy():
    return render_template("main.html", title="Мезозой")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
