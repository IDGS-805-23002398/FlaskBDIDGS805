<<<<<<< HEAD
from wtforms import Form
from wtforms import StringField, IntegerField, EmailField
from wtforms import validators

class UserForm(Form):
    id = IntegerField('id', [
        validators.Optional()  # Se usa Optional porque al registrar uno nuevo el ID suele estar vacío
    ])
   
    nombre = StringField('nombre', [
        validators.DataRequired(message='El nombre es requerido'),
        validators.length(min=4, max=20, message='Requiere min=4 max=20')
    ])
   
    apellidos = StringField('apellidos', [
        validators.DataRequired(message='El apellido es requerido')
    ])
   
    email = EmailField('correo', [
        validators.DataRequired(message='El correo es requerido'),
        validators.Email(message='Ingrese un correo válido')
    ])

    telefono = StringField('telefono', [
        validators.DataRequired(message='El teléfono es requerido'),
        validators.length(min=10, max=10, message='El teléfono debe tener 10 dígitos')
    ])
=======
from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField, EmailField
from wtforms import validators

class UserForm(FlaskForm):
    id = IntegerField("ID")
    
    nombre = StringField("Nombre", [
        validators.InputRequired(message="El campo es requerido"),
        validators.Length(min=4, max=10, message="El nombre debe tener entre 4 y 10 caracteres")
    ])
    
    apaterno = StringField("Apaterno", [
        validators.InputRequired(message="El campo es requerido")
    ])
    
    correo = EmailField("Correo", [
        validators.InputRequired(message="El campo es requerido"),
        validators.Email(message="Ingrese un correo válido")
    ])
>>>>>>> 9196a9e6e0165f67920910308665df1e9ee3db2a
