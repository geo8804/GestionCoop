from flask import render_template
import database

def run():
    myresult=database.Connect().consult('SELECT s.nombre, s.apellido, IFNULL(FORMAT(SUM(sa.monto),2),0.00) AS "montoAporte", sa.cuota, IFNULL(FORMAT(SUM(p.monto),2),0.00) AS "montoPrestamo", 0 AS "balancePrestamoActual" FROM socio s LEFT JOIN prestamo p ON(p.id_socio=s.id) LEFT JOIN socio_aporte sa ON(sa.id_socio=s.id) GROUP BY(s.id);')
    return render_template('/miembro/miembro-view.html',data=myresult)
