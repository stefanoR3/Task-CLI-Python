from flask import Flask
from config import Config

app = Flask(__name__) #needs the name to associate future data into the pacakge
app.config.from_object(Config)

from app import routes