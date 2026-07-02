from flask import render_template, request, redirect
import database
#import base64

def run():

    db = database.Connect()
    id=request.args.get('id')
    dataDepartamento=db.consult('SELECT id, nombre FROM departamento WHERE estado=1;')
    usuario=db.consult('SELECT id, nombre, apellido, telefono, direccion, nickname, id_departamento, IF(estado=1,"checked","") AS "estado", accesos FROM usuario WHERE id = %s LIMIT 1;',(id,))

    if(request.method=='POST'):
        id=request.form['id']
        nombre=request.form['nombre']
        apellido=request.form['apellido']
        telefono=request.form['telefono']
        direccion=request.form['direccion']
        nickname=request.form['nickname']
        idDepartamento=request.form['id_departamento']
        accesos='<>'.join(request.form.getlist('accesos[]'))
        
        #password=base64.b64encode(bytes(request.form['password'], 'utf-8'))

        estado=0
        if 'estado' in request.form:
            estado=1

        query='UPDATE usuario SET nombre = %s, apellido = %s, telefono = %s, direccion = %s, nickname = %s, id_departamento = %s, accesos = %s, estado = %s WHERE id = %s LIMIT 1;'
        value=(nombre,apellido,telefono,direccion,nickname,idDepartamento,accesos,estado,id)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/user/update?id="+id)

    accesos = usuario[0][8].split('<>')

    return render_template('/admins/user/update.html',title='Actualizar Usuario',id=id,usuario=usuario,dataDepartamento=dataDepartamento,accesos=accesos)