from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username  = StringField('Usernmame', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Submit')

class AddDeleteForm(FlaskForm):
    task = StringField('Task', validators=[DataRequired()])
    submit = SubmitField('submit')



