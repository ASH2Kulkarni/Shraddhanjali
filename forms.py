from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, FileField
from wtforms.validators import DataRequired
from flask_wtf.file import FileAllowed

class MemorialForm(FlaskForm):
    name = StringField('Name of Loved One', validators=[DataRequired()])
    birth_date = StringField('Birth Date')
    death_date = StringField('Death Date')
    tribute = TextAreaField('Tribute Message', validators=[DataRequired()])
    image = FileField('Upload a Photo', validators=[FileAllowed(['jpg', 'png', 'jpeg'])])
    submit = SubmitField('Create Memorial')