from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField,PasswordField
from wtforms.validators import DataRequired, Email, Length, NumberRange, EqualTo

# login class
class sign_in(FlaskForm):
    email = StringField('email', validators=[DataRequired(), Email(), Length(max = 254)])
    password = PasswordField('Password', validators=[DataRequired(),Length(min=8)])
    submit = SubmitField("Login")

# sign up class
class sign_up(sign_in):
    name  = StringField('Name', validators=[DataRequired(), Length(min = 2)])
    surname = StringField('Surname', validators=[DataRequired(), Length(min = 2)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField("Create Account")