from flask import render_template, request, redirect, flash
import database
import base64
import session

def run():
    id=''

    if(request.method=='POST'):
        id = request.form['id']
        id_socio = request.form['id_socio']

        data=database.Connect().consult('SELECT id, balance_capital, tasa_interes_vigente, no_cuota, no_cuota_pendiente, monto_cuota, fecha_registro FROM prestamo WHERE id = %s AND id_socio = %s AND estado=1 LIMIT 1;',(id,id_socio))

        if len(data) > 0:
            session.setSession('id',data[0][0])
            session.setSession('balance_capital',data[0][1])
            session.setSession('tasa_interes_vigente',data[0][2])
            session.setSession('no_cuota',data[0][3])
            session.setSession('no_cuota_pendiente',data[0][4])
            session.setSession('monto_cuota',data[0][5])

           # return render_template("/login/activado/homeTwo.html")
            return redirect('/monto')

        else:
            flash ("No existe este prestamo en su cuenta")
            flash ("Intentelo nuevamente")
            return render_template("/login/activado/homeTwo.html")

    return render_template("/login/activado/homeTwo.html")