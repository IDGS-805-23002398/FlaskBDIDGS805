from flask_sqlalchemy import SQLAlchemy
import datetime

db = SQLAlchemy()

class Alumnos(db.Model):
<<<<<<< HEAD
    __tablename__ = 'alumnos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    apellidos = db.Column(db.String(200)) 
    email = db.Column(db.String(120))
    telefono = db.Column(db.String(20))
    create_Date = db.Column(db.DateTime, default=datetime.datetime.now)
=======
    __tablename__ = 'alumnos'   # ojo: debe ser con doble guión bajo

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    apaterno = db.Column(db.String(50))
    email = db.Column(db.String(120))
    created_date = db.Column(
        db.DateTime,
        default=datetime.datetime.now
    )
>>>>>>> 9196a9e6e0165f67920910308665df1e9ee3db2a
