from flask import render_template, request, redirect
import database

def run():
    nombre=''
    ubicacion=''
    estado=''

    if(request.method=='POST'):
        nombre=request.form['nombre']
        ubicacion=request.form['ubicacion']

        estado=0
        if 'estado' in request.form:
            estado=1

        query='INSERT INTO departamento(nombre,ubicacion,estado) VALUES(%s, %s, %s)'
        value=(nombre,ubicacion,estado)
        validate=database.Connect().setQuery(query,value)

        if validate > 0:
            return redirect("/admins/departamento")

    return render_template('/admins/departamento/create.html',title='Crear Departamento')