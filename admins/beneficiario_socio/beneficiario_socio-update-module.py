from flask import render_template, request, redirect
import database

def run():
    db = database.Connect()
    id=request.args.get('id')
    idSocio=request.args.get('idSocio')
    where=(id,idSocio)
    beneSocio=db.consult('SELECT id, nombre, cedula, telefono, direccion, id_socio FROM beneficiario_socio WHERE id = %s AND id_socio = %s LIMIT 1;',where)

    if(request.method=='POST'):
        id=request.form['id']
        nombre=request.form['nombre']
        cedula=request.form['cedula']
        telefono=request.form['telefono']
        direccion=request.form['direccion']
        idSocio=request.form['id_socio']

        query='UPDATE beneficiario_socio SET nombre = %s, cedula = %s, telefono = %s, direccion = %s WHERE id = %s AND id_socio = %s LIMIT 1;'
        value=(nombre,cedula,telefono,direccion,id,idSocio)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/beneficiario_socio/update?idSocio="+idSocio+"&id="+id)

    return render_template('/admins/beneficiario_socio/update.html',title='Actualizar Beneficiario Socio',idSocio=idSocio,beneSocio=beneSocio)