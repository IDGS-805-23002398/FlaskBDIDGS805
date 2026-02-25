<<<<<<< HEAD
import os

class Config(object):
    SECRET_KEY = "ClaveSecreta"
    SESSION_COOKIE_SECURE = False

class DevelopmentConfig(Config):
    DEBUG = True
    # Usamos pymysql para conectar con XAMPP
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@localhost/bdidgs805'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
=======
import os 

from sqlalchemy import create_engine

class Config(object):
    SECRET_KEY="ClaveSecreta"
    SESSION_COOKIE_SECURE=False


class DevelopmentConfig(Config):
    DEBUG=True
    SQLALCHEMY_DATABASE_URI='mysql+pymysql://root:root@127.0.0.1/bdidgs805'
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    

    
>>>>>>> 9196a9e6e0165f67920910308665df1e9ee3db2a
