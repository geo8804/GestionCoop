from flask import render_template
import database

def run():
    myresult=database.Connect().consult('SELECT (s.id), s.nombre, s.apellido, s.sexo, s.cedula, s.direccion, s.telefono, s.email, DATE_FORMAT(s.fecha_registro, "%d/%m/%Y") AS "fecha_registro", s.estado, IFNULL(FORMAT(SUM(p.balance_capital),2),0.00) AS "montoPrestamo", IFNULL(FORMAT(sa.balance,2),0.00) AS "montoAporte" FROM socio s LEFT JOIN prestamo p ON(p.id_socio=s.id) LEFT JOIN (select SUM(deposito) AS "balance", id_socio FROM socio_aporte GROUP BY id_socio) sa ON(sa.id_socio=s.id) GROUP BY(s.id);')
    return render_template('/admins/socio/index.html',title='Socios',data=myresult)