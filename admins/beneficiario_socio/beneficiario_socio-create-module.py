from flask import render_template, request, redirect
import database
from datetime import datetime

def run():
    nombre=''
    cedula=''
    telefono=''
    direccion=''

    if(request.method=='POST'):
        nombre=request.form['nombre']
        cedula=request.form['cedula']
        telefono=request.form['telefono']
        direccion=request.form['direccion']
        idSocio=request.form['id_socio']
        fechaR=datetime.today().strftime('%Y-%m-%d')

        query='INSERT INTO beneficiario_socio(nombre,cedula,telefono,direccion,id_socio,fecha_registro) VALUES(%s, %s, %s, %s, %s, %s)'
        value=(nombre,cedula,telefono,direccion,idSocio,fechaR)
        validate=database.Connect().setQuery(query,value)

        if validate > 0:
            return redirect("/admins/beneficiario_socio?idSocio="+idSocio)

    return render_template('/admins/beneficiario_socio/create.html',title='Crear Beneficiario Socio',idSocio=request.args.get('idSocio'))