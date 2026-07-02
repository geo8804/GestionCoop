from flask import render_template
import database

def run():
    db = database.Connect()
    myresult=db.consult('SELECT p.id, FORMAT(p.balance_capital,2) AS "balance_capital", p.tasa_interes_vigente, p.no_cuota, FORMAT(p.monto_cuota,2) AS "monto_cuota", CONCAT(s.nombre," ",s.apellido) AS "nombreSocio", DATE_FORMAT(p.fecha_registro, "%d/%m/%Y") AS "fecha_registro", p.estado, dp.subStatus FROM prestamo p JOIN socio s ON(s.id=p.id_socio) JOIN (SELECT id_prestamo, IF(SUM(cuota_pagada) > 0, "Pendiente","Saldado") AS "subStatus" FROM detalle_prestamo GROUP BY id_prestamo) dp ON(dp.id_prestamo=p.id) ORDER BY p.id DESC;')
    return render_template('/admins/prestamo/index.html',title='Préstamos Principales',data=myresult)