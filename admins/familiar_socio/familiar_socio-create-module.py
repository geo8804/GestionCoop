from flask import render_template, request, redirect
import database
from datetime import datetime

def run():
    nombreConyuge=''
    telefono=''
    email=''
    nombreHijos=''

    if(request.method=='POST'):
        nombreConyuge=request.form['nombre_conyuge']
        telefono=request.form['telefono']
        email=request.form['email']
        nombreHijos=' '.join(request.form.getlist('hijos[]'))
        idSocio=request.form['id_socio']
        fechaR=datetime.today().strftime('%Y-%m-%d')

        query='INSERT INTO familiar_socio(nombre_conyuge,telefono,email,nombres_hijos,id_socio,fecha_registro) VALUES(%s, %s, %s, %s, %s, %s)'
        value=(nombreConyuge,telefono,email,nombreHijos,idSocio,fechaR)
        validate=database.Connect().setQuery(query,value)

        if validate > 0:
            return redirect("/admins/familiar_socio?idSocio="+idSocio)

    return render_template('/admins/familiar_socio/create.html',title='Crear Familiar Socio',idSocio=request.args.get('idSocio'))