from flask import Flask
#import mysql.connector

vulnapp = Flask(__name__)
vulnapp.config.from_object('app.config')

from app import routes