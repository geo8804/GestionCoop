from flask import render_template, request, redirect
import database
from datetime import datetime, timedelta

def run():
    balance_capital=''
    tasa_interes_vigente=''
    numero_cuota=''
    monto_cuota=''
    balance_interes=''
    balance_prestamo=''
    estado=''

    db = database.Connect()
    dataSocio=db.consult('SELECT id, CONCAT(nombre," ",apellido) AS "fullName" FROM socio WHERE estado=1;')

    if(request.method=='POST'):
        validate=0
        balance_capital=request.form['balance_capital']
        tasa_interes_vigente=request.form['tasa_interes_vigente']
        numero_cuota=request.form['numero_cuota']
        monto_cuota=request.form['monto_cuota']
        #balance_interes=request.form['balance_interes']
        #balance_prestamo=request.form['balance_prestamo']
        balance_interes=0
        balance_prestamo=0
        fecha_registro=datetime.now()
        id_socio=request.form['id_socio']

        estado=1
        #if 'estado' in request.form :
        #    estado=1

        query='INSERT INTO prestamo(balance_capital,tasa_interes_vigente,no_cuota,no_cuota_pendiente,monto_cuota,balance_interes,balance_prestamo,fecha_registro,id_socio,estado) VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)'
        value=(balance_capital,tasa_interes_vigente,numero_cuota,numero_cuota,monto_cuota,balance_interes,balance_prestamo,fecha_registro,id_socio,estado)
        validate=db.setQuery(query,value)

        if validate > 0:
            idPrestamo=db.getLastId()
            for i in range(int(numero_cuota)):
                query='INSERT INTO detalle_prestamo(cuota_pagada,id_prestamo,fecha_corte,fecha_pago) VALUES(%s, %s, %s, %s)'
                fechaCorte=datetime.now() + timedelta(((i + 1) * 30))
                value=(monto_cuota,idPrestamo,fechaCorte,'0000-00-00')
                validate=db.setQuery(query,value)

        if validate > 0:
            return redirect("/admins/prestamo")

    return render_template('/admins/prestamo/create.html',title='Crear Prestamos',dataSocio=dataSocio)
