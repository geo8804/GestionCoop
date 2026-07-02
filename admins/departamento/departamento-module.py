from flask import render_template
import database

def run():
    myresult=database.Connect().consult('SELECT id, nombre, ubicacion, estado FROM departamento;')
    return render_template('/admins/departamento/index.html',title='Departamentos Principales',data=myresult)