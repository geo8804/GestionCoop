from flask import render_template, request, redirect
import database
#import base64

def run():

    db = database.Connect()
    id=request.args.get('id')
    socio=db.consult('SELECT id, nombre, apellido, if(sexo="M","checked","") AS "sexoM", IF(sexo="F","checked","") AS "sexoF", cedula, telefono, direccion, email, IF(estado=1,"checked","") AS "estado", tipo FROM socio WHERE id = %s LIMIT 1;',(id,))

    if(request.method=='POST'):
        id=request.form['id']
        nombre=request.form['nombre']
        apellido=request.form['apellido']
        sexo=request.form['sexo']
        cedula=request.form['cedula']
        telefono=request.form['telefono']
        direccion=request.form['direccion']
        email=request.form['email']
        tipo=request.form['tipo']
        
        #password=base64.b64encode(bytes(request.form['password'], 'utf-8'))

        estado=0
        if 'estado' in request.form:
            estado=1

        query='UPDATE socio SET nombre = %s, apellido = %s, sexo = %s, cedula = %s, telefono = %s, direccion = %s, email = %s, estado = %s, tipo = %s WHERE id = %s LIMIT 1;'
        value=(nombre,apellido,sexo,cedula,telefono,direccion,email,estado,tipo,id)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/socio/update?id="+id)

    return render_template('/admins/socio/update.html',title='Actualizar Socio',id=id,socio=socio)