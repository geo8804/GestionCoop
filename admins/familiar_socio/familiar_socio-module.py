from flask import render_template
from flask import request
import database

def run():
    idSocio=request.args.get('idSocio')
    where=(idSocio,)
    myresult=database.Connect().consult('SELECT id, nombre_conyuge, telefono, email, nombres_hijos, DATE_FORMAT(fecha_registro, "%d/%m/%Y") AS "fecha_registro" FROM familiar_socio WHERE id_socio = %s LIMIT 1;',where)
    return render_template('/admins/familiar_socio/index.html',title='Familiar Socio Principal',idSocio=idSocio,data=myresult)