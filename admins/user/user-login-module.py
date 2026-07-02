from flask import render_template, request, redirect
import database
import base64
import session

def run():
    nickname=''

    if(request.method=='POST'):
        nickname = request.form['nickname']
        password = request.form['password']
        passCifrado = base64.b64encode(bytes(password, 'utf-8'))
        passCifrado = str(passCifrado).replace("b'","").replace("'","")

        data=database.Connect().consult('SELECT id, nickname, CONCAT(nombre," ",apellido) AS "fullName", password, accesos FROM usuario WHERE nickname = %s AND password = %s AND estado=1 LIMIT 1;',(nickname,passCifrado))

        if len(data) > 0 and password == str(base64.b64decode(data[0][3])).replace("b'","").replace("'",""):
            session.setSession('isLoginUser',True)
            session.setSession('nameUser',data[0][2])
            session.setSession('idUser',data[0][0])

            return redirect('/admins/')

    return render_template('/admins/user/login.html',title='Login',nickname=nickname)