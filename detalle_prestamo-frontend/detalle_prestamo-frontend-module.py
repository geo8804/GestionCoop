from flask import render_template
from flask import request
import database
import session

def run():
    idPrestamo=request.args.get('idPrestamo')
    db = database.Connect()
    idUser=session.getSession('idUserFront')
    where=(idUser,idPrestamo)
    myresult=db.consult('SELECT dp.id, dp.cuota_pagada, dp.fecha_corte, dp.fecha_pago FROM detalle_prestamo dp JOIN prestamo p ON (p.id=dp.id_prestamo AND p.id_socio=%s) WHERE id_prestamo = %s ORDER BY id DESC;',where)
    return render_template('/detalle_prestamo-frontend/index.html',title='Detalle de Cuotas de Prestamos ',idPrestamo=idPrestamo,data=myresult)
