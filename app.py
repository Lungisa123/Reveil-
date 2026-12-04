from cs50 import SQL
from flask import Flask, redirect, render_template, session
from flask_session import Session
from datetime import timedelta



app = Flask(__name__)

# session configuration ?permanent sessions that last for 30 days // stores on server side

app.config["SESSION_PERMANENT"] = True
app.config["SESSION_TYPE"] = "filesystem"
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days = 30)
Session(app)

# This is temporary and we will migrate to ORMS instead
db = SQL("sqlite:///Reveil.db")

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/product")
def product():
    return render_template("product.html")

# login route
@app.route("/login")
def login():
    #todo
    return "sho"

# Create New account
@app.route("/Regiter")
def register():
    # todo
    return "shoo"

@app.route("/logout")
def logout():
    # forget user
    session.clear()

    # redirect home
    return redirect("/")