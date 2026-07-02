from flask import render_template, request, redirect
import database

def run():
    db = database.Connect()
    id=request.args.get('id')
    idSocio=request.args.get('idSocio')
    where=(id,idSocio)
    familiaSocio=db.consult('SELECT * FROM familiar_socio WHERE id = %s AND id_socio = %s LIMIT 1;',where)

    hijos = familiaSocio[0][4].split('<>')

    if(request.method=='POST'):
        id=request.form['id']
        nombreConyuge=request.form['nombre_conyuge']
        telefono=request.form['telefono']
        email=request.form['email']
        nombreHijos=' '.join(request.form.getlist('hijos[]'))
        idSocio=request.form['id_socio']

        query='UPDATE familiar_socio SET nombre_conyuge = %s, telefono = %s, email = %s, nombres_hijos = %s WHERE id = %s AND id_socio = %s LIMIT 1;'
        value=(nombreConyuge,telefono,email,nombreHijos,id,idSocio)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/familiar_socio/update?idSocio="+idSocio+"&id="+id)

    return render_template('/admins/familiar_socio/update.html',title='Actualizar Familiar Socio',idSocio=idSocio,familiaSocio=familiaSocio,hijos=hijos)