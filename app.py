from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from forms import MemorialForm
from models import db, Memorial
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def index():
    memorials = Memorial.query.order_by(Memorial.created_at.asc()).all()
    # print("Memorials in DB:", memorials)
    return render_template('index.html', memorials=memorials)


# @app.route('/')
# def index():
#     memorials = Memorial.query.order_by(Memorial.created_at.desc()).all()
#     return render_template('index.html', memorials=memorials)

@app.route('/create', methods=['GET', 'POST'])
def create_memorial():
    form = MemorialForm()
    if form.validate_on_submit():
        filename = None
        if form.image.data:
            image = form.image.data
            filename = secure_filename(image.filename)
            image.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        new_memorial = Memorial(
            name=form.name.data,
            birth_date=form.birth_date.data,
            death_date=form.death_date.data,
            tribute=form.tribute.data,
            image_filename=filename
        )
        db.session.add(new_memorial)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('create.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)



# from flask import Flask, render_template
# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from flask import Flask, render_template, redirect, url_for, request
# from flask_sqlalchemy import SQLAlchemy
# from forms import MemorialForm
# import os




# app = Flask(__name__)
# app.config['SECRET_KEY'] = 'your-secret-key'
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

# db = SQLAlchemy(app)
# migrate = Migrate(app, db)

# from models import User, Memorial, Message


# @app.route('/')
# def index():
#     return render_template('index.html')
# @app.route('/create', methods=['GET', 'POST'])
# def create_memorial():
#     form = MemorialForm()
#     if form.validate_on_submit():
#         new_memorial = Memorial(
#             name=form.name.data,
#             birth_date=form.birth_date.data,
#             death_date=form.death_date.data,
#             tribute=form.tribute.data,
#             image_filename=None,  # We'll add image upload later
#             user_id=1  # Temporary: assume user ID 1
#         )
#         db.session.add(new_memorial)
#         db.session.commit()
#         return redirect(url_for('index'))
#     return render_template('create.html', form=form)
# from models import Memorial

# @app.route('/')
# def index():
#     memorials = Memorial.query.order_by(Memorial.created_at.desc()).all()
#     return render_template('index.html', memorials=memorials)


# if __name__ == '__main__':
#     app.run(debug=True)