from flask import render_template
from flask import request
import database

def run():
    idPrestamo=request.args.get('idPrestamo')
    db = database.Connect()
    
    where=(idPrestamo,)
    myresult=db.consult('SELECT id, FORMAT(cuota_pagada,2) AS "cuota_pagada", DATE_FORMAT(fecha_corte, "%d/%m/%Y") AS "fecha_corte", DATE_FORMAT(fecha_pago, "%d/%m/%Y") AS "fecha_pago" FROM detalle_prestamo WHERE id_prestamo = %s ORDER BY id DESC;',where)
    existR=db.consult('SELECT COUNT(1) FROM detalle_prestamo WHERE cuota_pagada > 0 AND id_prestamo = %s LIMIT 1;',where)[0][0]

    return render_template('/admins/detalle_prestamo/index.html',title='Detalle Préstamo',existR=existR,idPrestamo=idPrestamo,data=myresult)