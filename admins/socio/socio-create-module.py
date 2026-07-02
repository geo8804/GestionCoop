from flask import render_template, request, redirect
import database
from datetime import datetime
import base64

def run():
    nombre=''
    apellido=''
    sexo=''
    cedula=''
    telefono=''
    direccion=''
    email=''
    estado=''

    if(request.method=='POST'):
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

        if validate > 0:
            return redirect("/admins/socio")

    return render_template('/admins/socio/create.html',title='Crear Socio')