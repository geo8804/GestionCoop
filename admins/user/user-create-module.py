from flask import render_template, request, redirect
import database
from datetime import datetime
import base64

def run():
    nombre=''
    apellido=''
    telefono=''
    direccion=''
    nickname=''
    estado=''

    db = database.Connect()
    dataDepartamento=db.consult('SELECT id, nombre FROM departamento WHERE estado=1;')

    if(request.method=='POST'):
        nombre=request.form['nombre']
        apellido=request.form['apellido']
        telefono=request.form['telefono']
        direccion=request.form['direccion']
        nickname=request.form['nickname']
        password=base64.b64encode(bytes(request.form['password'], 'utf-8'))
        idDepartamento=request.form['id_departamento']
        accesos='<>'.join(request.form.getlist('accesos[]'))
        fechaR=datetime.today().strftime('%Y-%m-%d')

        estado=0
        if 'estado' in request.form:
            estado=1

        query='INSERT INTO usuario(nombre,apellido,telefono,direccion,nickname,password,id_departamento,accesos,fecha_registro,estado) VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)'
        value=(nombre,apellido,telefono,direccion,nickname,password,idDepartamento,accesos,fechaR,estado)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/user")

    return render_template('/admins/user/create.html',title='Crear Usuarios',dataDepartamento=dataDepartamento)