from flask import render_template
from flask import request
import database

def run():
    idSocio=request.args.get('idSocio')
    where=(idSocio,)
    myresult=database.Connect().consult('SELECT id, nombre, cedula, telefono, direccion, DATE_FORMAT(fecha_registro, "%d/%m/%Y") AS "fecha_registro" FROM beneficiario_socio WHERE id_socio = %s LIMIT 1;',where)
    return render_template('/admins/beneficiario_socio/index.html',title='Beneficiario Socio Principal',idSocio=idSocio,data=myresult)