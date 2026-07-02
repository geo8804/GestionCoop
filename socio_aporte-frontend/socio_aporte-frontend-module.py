from flask import render_template
import database
import session


def run():
    db = database.Connect()
    idUser=session.getSession('idUserFront')
    myresult=db.consult('SELECT sa.*, CONCAT(s.nombre," ",s.apellido) AS "nombreSocio" FROM socio_aporte sa JOIN socio s ON(s.id=sa.id_socio) WHERE sa.id_socio=%s;',(idUser,))
    return render_template('/socio_aporte-frontend/index.html',title='Aportes Realizados',data=myresult)

