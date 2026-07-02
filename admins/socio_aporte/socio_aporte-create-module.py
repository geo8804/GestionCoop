from flask import render_template, request, redirect
import database
from datetime import datetime
from decimal import Decimal

def run():
    #retiro=0.00
    deposito=0.00
    intereses=0.00
    balance=0.00

    db = database.Connect()
    dataSocio=db.consult('SELECT id, CONCAT(nombre," ",apellido) AS "fullName" FROM socio WHERE estado=1;')

    if(request.method=='POST'):
        #retiro=Decimal(request.form['retiro'])
        deposito=Decimal(request.form['deposito'])
        intereses=Decimal(request.form['intereses'])
        idSocio=request.form['id_socio']
        fecha=datetime.now()

        dataAporter=db.consult('SELECT balance FROM socio_aporte WHERE id_socio = %s ORDER BY id DESC LIMIT 1;',(idSocio,))
        balanceAnterior = dataAporter[0][0] if len(dataAporter) > 0 else 0
        balance = ((balanceAnterior + deposito))

        query='INSERT INTO socio_aporte(deposito,intereses,balance,id_socio,fecha) VALUES(%s, %s, %s, %s, %s);'
        value=(deposito,intereses,balance,idSocio,fecha)
        validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/socio_aporte")

    return render_template('/admins/socio_aporte/create.html',title='Crear Socio Aporte',dataSocio=dataSocio)
