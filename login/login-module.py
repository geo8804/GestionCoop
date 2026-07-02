from flask import render_template, request, redirect, flash
import database
import base64
import session

def run():
    email=''

    if(request.method=='POST'):
        email = request.form['email']
        password = request.form['password']
        passCifrado = base64.b64encode(bytes(password, 'utf-8'))
        passCifrado = str(passCifrado).replace("b'","").replace("'","")

        data=database.Connect().consult('SELECT id, nombre, apellido, email, CONCAT(nombre," ",apellido) AS "fullName", password, tipo, accesos FROM socio WHERE email = %s AND password = %s AND estado=1 LIMIT 1;',(email,passCifrado))

        if len(data) > 0 and password == str(base64.b64decode(data[0][5])).replace("b'","").replace("'",""):
            session.setSession('isLoginUserFront',True)
            session.setSession('idUserFront',data[0][0])
            session.setSession('nombreUserFront',data[0][1])
            session.setSession('apellidoUserFront',data[0][2])
            session.setSession('emailUserFront',data[0][3])
            session.setSession('tipoUserFront',data[0][6])
 
           # return render_template("/login/activado/homeTwo.html")
            return redirect('/activado')

        else:
            flash ("Usuario o contraseña no válido")
            flash ("Intentelo nuevamente")
            return render_template("/login/login-view.html")

    return render_template('/login/login-view.html',title='Login',email=email)
