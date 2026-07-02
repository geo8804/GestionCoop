from flask import render_template
import database

def run():
    myresult=database.Connect().consult('SELECT u.id, u.nombre, u.apellido, u.telefono, d.nombre AS "nombreDepartamento", u.nickname, DATE_FORMAT(u.fecha_registro, "%d/%m/%Y") AS "fecha_registro", u.estado FROM usuario u JOIN departamento d ON(d.id=u.id_departamento);')
    return render_template('/admins/user/index.html',title='Usuario Principal',data=myresult)