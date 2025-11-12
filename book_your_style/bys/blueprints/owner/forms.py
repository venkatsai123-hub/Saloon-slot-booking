from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FloatField, SubmitField
from wtforms.validators import DataRequired

class ServiceForm(FlaskForm):
    name = StringField('Service Name', validators=[DataRequired()])
    duration_mins = IntegerField('Duration (mins)', validators=[DataRequired()])
    price = FloatField('Price', validators=[DataRequired()])
    submit = SubmitField('Add Service')