from flask import Flask, redirect, render_template

# session configuration


app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/product")
def product():
    return render_template("product.html")