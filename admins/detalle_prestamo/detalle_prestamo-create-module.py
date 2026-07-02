from flask import render_template, request, redirect
import database
from decimal import Decimal
from datetime import datetime

def run():
    cuota_pagada=''
    validate = 0
    
    idPrestamo=request.args.get('idPrestamo')
    
    db = database.Connect()
    where=(idPrestamo,)
    myresult=db.consult('SELECT dp.cuota_pagada, SUM(dp.cuota_pagada) AS "cuotaMaxima", DATE_FORMAT(dp.fecha_corte, "%d/%m/%Y") AS "fecha_corte", p.monto_cuota FROM detalle_prestamo dp JOIN prestamo p ON(p.id=dp.id_prestamo) WHERE dp.id_prestamo = %s AND dp.cuota_pagada > 0 ORDER BY dp.fecha_corte LIMIT 1;',where)

    cuotaPagada = '0.00'
    cuotaMaxima = '0.00'
    fechaCorte = '0000-00-00'
    montoCuota = '0.00'

    if myresult[0][0] != None:
        cuotaPagada = Decimal(myresult[0][0])
        cuotaMaxima = Decimal(myresult[0][1])
        fechaCorte = myresult[0][2]
        montoCuota = Decimal(myresult[0][3])

    if request.method=='POST':
        cuota_pagada=Decimal(request.form['cuota_pagada'])
        idPrestamo=request.form['id_prestamo']

        if cuota_pagada <= cuotaMaxima:
            dPrestamo=db.consult('SELECT id, cuota_pagada FROM detalle_prestamo WHERE id_prestamo = %s AND cuota_pagada > 0 ORDER BY fecha_corte;',(idPrestamo,))
            cuotaResultante = cuota_pagada
            query='UPDATE detalle_prestamo SET cuota_pagada = %s, fecha_pago = %s WHERE id = %s LIMIT 1;'
            fecha_registro=datetime.now()
            for valueP in dPrestamo:
                if cuotaResultante >= montoCuota:
                    value=(0,fecha_registro,valueP[0])
                    validate=db.setQuery(query,value)
                    cuotaResultante = (cuotaResultante - montoCuota)
                elif cuotaResultante >= valueP[1]:
                    value=(0,fecha_registro,valueP[0])
                    validate=db.setQuery(query,value)
                    cuotaResultante = (cuotaResultante - valueP[1])
                else:
                    v = (valueP[1] - cuotaResultante)
                    fR = fecha_registro if cuotaResultante > 0 else '0000-00-00'

                    value=(v,fR,valueP[0])
                    db.setQuery(query,value)
                    validate=True
                    break

            if validate > 0:
                return redirect("/admins/detalle_prestamo?idPrestamo="+idPrestamo)

    return render_template('/admins/detalle_prestamo/create.html',title='Crear Familiar Socio',idPrestamo=idPrestamo,cuotaPagada=cuotaPagada,cuotaMaxima=cuotaMaxima,fechaCorte=fechaCorte)