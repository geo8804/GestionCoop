from flask import render_template
import database
import session

def run():
    db = database.Connect()
    idUser=session.getSession('idUserFront')
    myresult=db.consult('SELECT p.*, CONCAT(s.nombre," ",s.apellido) AS "nombreSocio" FROM prestamo p JOIN socio s ON(s.id=p.id_socio) WHERE p.id_socio=%s;',(idUser,))
    return render_template('/prestamo-frontend/index.html',title='Préstamos Principales',data=myresult)