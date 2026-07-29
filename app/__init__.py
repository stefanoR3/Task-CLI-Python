from flask import Flask
from config import Config
from flask_migrate import Migrate #flask db init creates migration repo
from flask_sqlalchemy import SQLAlchemy

#needs the name to associate future data into the pacakge
app = Flask(__name__)

app.config.from_object(Config)

#db can be seen as an engine (factory to new connections)
db = SQLAlchemy(app)

 #every time a change is made, a migrate script is added to the migration repo
 #migration scripts are executed in order of their creation
 #the migration scripts can be used later on to recreate the db on another pc 
migrate = Migrate(app, db) #database migration engine

from app import routes, models