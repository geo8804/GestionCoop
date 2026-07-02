from flask import redirect
import session

def run():
    session.destroySession('isLoginSocio')
    session.destroySession('nameSocio')
    session.destroySession('idSocio')
    session.destroySession('accesoSocio')
    return redirect('/admins/socio/login')