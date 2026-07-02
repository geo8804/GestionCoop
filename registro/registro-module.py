from flask import render_template, request, flash
from datetime import datetime
import base64
import database

def run():

    if request.method == 'GET':
        return render_template('/registro/registro-view.html')
    
    else:
        nombre=request.form['nombre']
        apellido=request.form['apellido']
        sexo=request.form['sexo']
        cedula=request.form['cedula']
        telefono=request.form['telefono']
        direccion=request.form['direccion']
        email=request.form['email']
        password=base64.b64encode(bytes(request.form['password'], 'utf-8'))
        fechaR=datetime.today().strftime('%Y-%m-%d')

        estado=0
        if 'estado' in request.form:
            estado=1

        query='INSERT INTO socio(nombre,apellido,sexo,cedula,telefono,direccion,email,password,fecha_registro,estado) VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)'
        value=(nombre,apellido,sexo,cedula,telefono,direccion,email,password,fechaR,estado)
        validate=database.Connect().setQuery(query,value)
    
    flash ("Registro completado, por favor inicie sesion")
    return render_template("/login/login-view.html")