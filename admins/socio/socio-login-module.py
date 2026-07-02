from flask import render_template, request, redirect
import database
import base64
import session

def run():
    email=''

    if(request.method=='POST'):
        email=request.form['email']
        password = request.form['password']
        passCifrado = base64.b64encode(bytes(password, 'utf-8'))
        passCifrado = str(passCifrado).replace("b'","").replace("'","")

        data=database.Connect().consult('SELECT id, email, CONCAT(nombre," ",apellido) AS "fullName", password, accesos FROM socio WHERE email = %s AND password = %s AND estado=1 LIMIT 1;',(email,passCifrado))

        if len(data) > 0 and password == str(base64.b64decode(data[0][3])).replace("b'","").replace("'",""):
            session.setSession('isLoginSocio',True)
            session.setSession('nameSocio',data[0][2])
            session.setSession('idSocio',data[0][0])

            return redirect('/admins/')

    return render_template('/admins/socio/login.html',title='Login',email=email)