import session
import database

class Access:
    def run(self,module,action): #funcion principar donde validaremos los accesos
        url=module+'/'+action
        if url in self.getModuleAccessLogin():
            return self.verifyAuthorization()
        elif url in self.getModuleNotAccessInLogin():
            return self.verifyNotAuthorization()
        else:
            return dict(url='/admins')

    def verifyAuthorization(self): #Esta funcion es para ver si el usuario esta logeado y obtener a que modulos tiene accesos
        if session.getSession('isLoginUser'):
            idUser = session.getSession('idUser')
            if idUser > 0:
                accesos=database.Connect().consult('SELECT accesos FROM usuario WHERE id = %s AND estado=1 LIMIT 1;',(idUser,))
                session.setSession('accesoUser',accesos[0][0].split('<>'))
            return dict(validate=True)

        else:
            return dict(url='/admins/user/login')

    def verifyNotAuthorization(self): #Esta funcion va a redirigir o dejar pasar de acuerdo a lo que determinamos en la funcion getModuleNotAccessInLogin
        if session.getSession('isLoginUser'):
            return dict(url='/admins')
        else:
            return dict(validate=True)

    def getModuleAccessLogin(self): #Esta funcion es donde definimos los modulos permitido por el usuario
        accesos = session.getSession('accesoUser')
        accesos = accesos if accesos else ''

        modules = ['home/']
        modules.append('user/logout')

        if 'socio' in accesos: #ACCESO A SOCIO
            modules.append('socio/')
            if 'socio-create' in accesos:
                modules.append('socio/create')
            if 'socio-update' in accesos:
                modules.append('socio/update')

        if 'socio_aporte' in accesos: #ACCESO A SOCIO APORTE
            modules.append('socio_aporte/')
            if 'socio_aporte-create' in accesos:
                modules.append('socio_aporte/create')

        if 'prestamo' in accesos: #ACCESO A PRESTAMO
            modules.append('prestamo/')
            if 'prestamo-create' in accesos:
                modules.append('prestamo/create')
            if 'prestamo-update' in accesos:
                modules.append('prestamo/update')

        if 'detalle_prestamo' in accesos: #ACCESO A DETALLE PRESTAMO
            modules.append('detalle_prestamo/')
            if 'detalle_prestamo-create' in accesos:
                modules.append('detalle_prestamo/create')

        if 'familiar_socio' in accesos: #ACCESO A FAMILIAR SOCIO
            modules.append('familiar_socio/')
            if 'familiar_socio-create' in accesos:
                modules.append('familiar_socio/create')
            if 'familiar_socio-update' in accesos:
                modules.append('familiar_socio/update')

        if 'beneficiario_socio' in accesos: #ACCESO A BENEFICIARIO SOCIO
            modules.append('beneficiario_socio/')
            if 'beneficiario_socio-create' in accesos:
                modules.append('beneficiario_socio/create')
            if 'beneficiario_socio-update' in accesos:
                modules.append('beneficiario_socio/update')

        if 'departamento' in accesos: #ACCESO A DEPARTAMENTO
            modules.append('departamento/')
            if 'departamento-create' in accesos:
                modules.append('departamento/create')
            if 'departamento-update' in accesos:
                modules.append('departamento/update')

        if 'user' in accesos: #ACCESO A USUARIO
            modules.append('user/')
            if 'user-create' in accesos:
                modules.append('user/create')
            if 'user-update' in accesos:
                modules.append('user/update')

        return modules

    #Esta funcion es para evitar que se acceso sin sentido a los modulo.
    #Ejemplo: si ya estoy logueado no tiene sentido entrar al login o registrar
    def getModuleNotAccessInLogin(self): 
        modules=('user/login')
        return modules

    #def getModuleAccessFree(self): 
    #    modules=('user/login')
    #    return modules
	