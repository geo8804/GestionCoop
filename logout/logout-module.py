from flask import redirect, flash
import session

def run():
    session.destroySession('isLoginUserFront')
    session.destroySession('idUserFront')
    session.destroySession('nombreUserFront')
    session.destroySession('apellidoUserFront')
    session.destroySession('emailUserFront')
    session.destroySession('tipoUserFront')
    flash ("Ha cerrado sesión satisfatoriamente!")
    return redirect('/login')
  