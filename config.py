import os

class Config(object):
    SECRET_KEY = "ClaveSecreta"
    SESSION_COOKIE_SECURE = False

class DevelopmentConfig(Config):
    DEBUG = True
    # Usamos pymysql para conectar con XAMPP
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@localhost/bdidgs805'
    SQLALCHEMY_TRACK_MODIFICATIONS = False