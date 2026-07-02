from flask import redirect
import session

def run():
    session.destroySession('isLoginUser')
    session.destroySession('nameUser')
    session.destroySession('idUser')
    session.destroySession('accesoUser')
    return redirect('/admins/user/login')