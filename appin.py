from flask import Flask
from flask_sqlaclchemy import SQLalchemy
from .database import db

def create_app(config=None):
  app = Flask(__name__)
  app.config.from_mapping(
    SQLALCHEMY_DATABASE_URI=sqlite:///medications.db',
    SQLALCHEMY_TRACK_MODIFICATIONS=FALSE;
)

  if config: 
    app.config.update(config)

db.init_app(app)

with app.app_context():
  from . import routes # starts routes\
  db.create_all()

return app

