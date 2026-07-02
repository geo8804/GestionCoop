from flask import render_template, request, redirect
import database

def run():

    db = database.Connect()
    id=request.args.get('id')
    departamento=db.consult('SELECT id, nombre, ubicacion, IF(estado=1,"checked","") AS "estado" FROM departamento WHERE id = %s LIMIT 1;',(id,))

    if(request.method=='POST'):
        id=request.form['id']
        nombre=request.form['nombre']
        ubicacion=request.form['ubicacion']

        estado=0
        if 'estado' in request.form:
            estado=1

        query='UPDATE departamento SET nombre = %s, ubicacion = %s, estado = %s WHERE id = %s LIMIT 1;'
        value=(nombre,ubicacion,estado,id)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/departamento/update?id="+id)

    return render_template('/admins/departamento/update.html',title='Actualizar departamento',id=id,departamento=departamento)