from cs50 import SQL
from flask import Flask, redirect, render_template, session, request
from flask_session import Session
from flask_limiter.util import get_remote_address
from flask_limiter import Limiter
from datetime import timedelta
#
import secrets 
# security
from werkzeug.security import check_password_hash, generate_password_hash


from formz import sign_in,sign_up

app = Flask(__name__)

# session configuration ?permanent sessions that last for 30 days // stored  server side as files

app.config["SESSION_PERMANENT"] = True
app.config["SESSION_TYPE"] = "filesystem"
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days = 30)
Session(app)

# This is temporary and we will migrate to ORMS instead
db = SQL("sqlite:///Reveil.db")

# constructor call for limiter to ensure limited amount of account creation per hour
limiter = Limiter( key_func = get_remote_address, app = app, default_limits = ["30 per day","15 per hour"])

# Create temporary development key
app.config["SECRET_KEY"] = "temporary-development-key..this will be replaced before deployment"

@app.route("/")
def index():
    return render_template("index.html")

######## The ff route are temp n were used for testing #########
@app.route("/shop")
def shop():
    return render_template("shop.html")

@app.route("/product")
def product():
    return render_template("product.html")

@app.route("/profile")
def profile():
    return render_template("register.html")
########## deletion ends here ###################


# login route
@app.route("/login")
def login():
    #todo
    # show profile if logged in
    # login
    # else redirect  to register
    return "sho"

# Create New account
@app.route("/register", methods = ["GET", "POST"])
#@limiter.limit("10 per hour")
def register():
    form = sign_up()

    if request.method == "POST":

        # verify if all form conditions are met
        if form.validate_on_submit():
            
            # Get user data
            name = form.name.data
            surname = form.surname.data
            email = form.email.data
            password = form.password.data

            # insert user in the db

            try:
                #db.execute("BEGIN TRANSACTION")
                db.execute("""INSERT INTO users 
                          (name, surname, email, hash) 
                          VALUES (?,?,?,?)""",
                          name.capitalize(), surname.capitalize(),email.lower(), generate_password_hash(password))
                #db.execute("COMMIT")

            except ValueError:
                return render_template(" register.html", form = form, message = "Account already exists :(" )

        # conditions violated by user
        else:
            return render_template("register.html", form = form)


    else:
        return render_template("register.html", form = form)

@app.route("/logout")
def logout():
    # forget user
    session.clear()

    # redirect home
    return redirect("/")