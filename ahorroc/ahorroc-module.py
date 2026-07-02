from flask import render_template, request, redirect, flash
import database
import base64
import session

def run():
    id=''

    if(request.method=='POST'):
        id = request.form['id']
        id_socio = request.form['id_socio']

        data=database.Connect().consult('SELECT id, balance FROM socio_aporte WHERE id = %s AND id_socio = %s;',(id,id_socio))

        if len(data) > 0:
            session.setSession('id',data[0][0])
            session.setSession('balance',data[0][1])

           # return render_template("/login/activado/homeTwo.html")
            return redirect('/montoahorro')

        else:
            flash ("No existe esta cuenta de ahorro en su usuario")
            flash ("Intentelo nuevamente")
            return render_template("/login/activado/homeTwo.html")

    return render_template("/login/activado/homeTwo.html")