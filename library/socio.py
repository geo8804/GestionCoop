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
            return dict(url='/')

    def verifyAuthorization(self): #Esta funcion es para ver si el usuario esta logeado y obtener a que modulos tiene accesos
        if session.getSession('isLoginSocio'):
            idSocio = session.getSession('idSocio')
            if idSocio > 0:
                accesos=database.Connect().consult('SELECT accesos FROM socio WHERE id = %s AND estado=1 LIMIT 1;',(idSocio,))
                session.setSession('accesoSocio',accesos[0][0])
            return dict(validate=True)
        else:
            return dict(url='/socio/login')

    def verifyNotAuthorization(self): #Esta funcion va a redirigir o dejar pasar de acuerdo a lo que determinamos en la funcion getModuleNotAccessInLogin
        if session.getSession('isLoginSocio'):
            return dict(url='/')
        else:
            return dict(validate=True)

    def getModuleAccessLogin(self): #Esta funcion es donde definimos los modulos permitido por el usuario
        accesos = session.getSession('accesoSocio')
        accesos = accesos if accesos else ''
        accesos = accesos.split('<>')

        modules = ['home/']
        modules.append('socio/logout')

        if 'socio' in accesos: #ACCESO A SOCIO
            modules.append('socio/')

        if 'socio_aporte' in accesos: #ACCESO A SOCIO_APORTE
            modules.append('socio_aporte/')

        return modules

    #Esta funcion es para evitar que se acceso sin sentido a los modulo.
    #Ejemplo: si ya estoy logueado no tiene sentido entrar al login o registrar
    def getModuleNotAccessInLogin(self): 
        modules=('socio/login')
        return modules

    #def getModuleAccessFree(self): 
    #    modules=('user/login')
    #    return modules
	