from flask import render_template
import database

def run():
    db = database.Connect()
    myresult=db.consult('SELECT sa.id, DATE_FORMAT(sa.fecha, "%d/%m/%Y") AS "fecha_registro", FORMAT(sa.deposito,2) AS "deposito", FORMAT(sa.balance,2) AS "balance", sa.id_socio, CONCAT(s.nombre," ",s.apellido) AS "nombreSocio" FROM socio_aporte sa JOIN socio s ON(s.id=sa.id_socio);')
    return render_template('/admins/socio_aporte/index.html',title='Aportes Socio Principal',data=myresult)