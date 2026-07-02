from importlib import import_module
from flask import Flask, redirect, flash, render_template, request
import sys, os
from wtforms import Form, validators, PasswordField
#import MySQLdb
#from flask_mysqldb import MySQL
from flask_mail import Mail
import base64

#Este codigo desactiva el uso de cache
sys.dont_write_bytecode = True

#Esta funcionalidad es para registrar la ruta de las carpeta que contendran los archivos 
#a la cual uno estaria importando, OJO: las importaciones proveniente de las carpeta que
#uno defina debe ser puesta despues no antes.
sys.path.append('library')

import socio, user, database

db = database.Connect()
#database = MySQLdb.connect("localhost", "root", "")
#cursor = database.cursor()

app=Flask(__name__)
app.secret_key = 'super secret key' #Este codigo nos permite el uso y cifrado de las sessiones, su uso es obligatorio cuando se va a trabajar con "from flask import session"
mail = Mail(app)
#mysql = MySQL(app)

app.config.from_pyfile('root.cfg')

@app.route('/')
@app.route('/<nameModule>',methods=['GET','POST'])
@app.route('/<nameModule>/<nameAction>',methods=['GET','POST'])
def index(nameModule='home',nameAction=''):
    result='Error 404. Página no encontrada'

    #Aqui empezamos a verificar una serie de accesos que si todo marcha bien dejara que llames al modulos que estas buscando
    #de lo contrario te va a redirigir a los destino establecidos en los accesos
    #router=user.Access().run(nameModule,nameAction)
    #if router.get('validate') != True:
    #    return redirect(router.get('url'))
    #print(nameModule+'/'+nameModule+'-'+nameAction+'-module.py')
    if nameAction == '' and os.path.isfile(nameModule+'/'+nameModule+'-module.py'): #Comprobamos si el archivo del modulo existe
        #Esto son importaciones dinamica donde recibe dos parametros que son:
        #1- ruta del archivo a exportar
        #2- ruta de carpeta donde se encuentra el archivo
        result = import_module('.'+nameModule+'-module',nameModule).run()

    elif os.path.isfile(nameModule+'/'+nameModule+'-'+nameAction+'-module.py'):
        result = __import__('.'+nameModule+'-'+nameAction+'-module',nameModule).run()

    return result

@app.route('/admins/')
@app.route('/admins/<nameModule>',methods=['GET','POST'])
@app.route('/admins/<nameModule>/<nameAction>',methods=['GET','POST'])
def admins(nameModule='home',nameAction=''):
    result='Error 404. Página no encontrada'

    #Aqui empezamos a verificar una serie de accesos que si todo marcha bien dejara que llames al modulos que estas buscando
    #de lo contrario te va a redirigir a los destino establecidos en los accesos
    router=user.Access().run(nameModule,nameAction)
    if router.get('validate') != True:
        return redirect(router.get('url'))

    if nameAction == '' and os.path.isfile('admins/'+nameModule+'/'+nameModule+'-module.py'): #Comprobamos si el archivo del modulo existe
        result = import_module('.'+nameModule+'-module','admins.'+nameModule).run() #Esto son importaciones dinamica

    elif os.path.isfile('admins/'+nameModule+'/'+nameModule+'-'+nameAction+'-module.py'):
        result = import_module('.'+nameModule+'-'+nameAction+'-module','admins.'+nameModule).run()

    return result

#Revisar @app.route('/admins/<nameModule>/<nameAction>',methods=['GET','POST'])
class reset_password(Form):
    password = PasswordField('Contraseña',
                             [validators.DataRequired(), validators.Length(min=6, max=100),
                              validators.EqualTo('confirm', message='Las contraseñas no coinciden')])
    confirm = PasswordField('Confirmar Contraseña', [validators.DataRequired()])


@app.route("/user_reset_password/<id>", methods=['GET', 'POST'])
def user_reset_password(id):
    form = reset_password(request.form)
    if request.method == 'POST' and form.validate():
        #cur = mysql.connection.cursor()
        #cur.execute("SELECT reset_password_permission FROM socio WHERE id = %s AND permission='user'", [id])
        dataSocio=db.consult("SELECT reset_password_permission FROM socio WHERE id = %s AND permission='user' LIMIT 1;", (id,))
        #permission = cur.fetchone()
        #password_permission = permission['reset_password_permission']dataSocio
        password_permission = dataSocio[0][0]
        if password_permission == 'reset':
            encrypted_password = base64.b64encode(bytes(request.form['password'], 'utf-8'))
            #cur.execute("UPDATE socio SET password = %s WHERE id = %s AND permission='user'", [encrypted_password, id])
            #cur.execute("UPDATE socio SET reset_password_permission = 'no_reset' WHERE id = %s AND permission='user'", [id])
            #mysql.connection.commit()
            #cur.close()
            db.setQuery("UPDATE socio SET password = %s WHERE id = %s AND permission='user'", (encrypted_password, id))
            db.setQuery("UPDATE socio SET reset_password_permission = 'no_reset' WHERE id = %s AND permission='user'", (id,))
            flash("Ha cambiado su contraseña satisfactoriamente, por favor INICIE SESIÓN!", "success")
            return render_template('/login/login-view.html',title='Login')
        else:
            #cur.close()
            flash("Usted ya ha cambiado su contraseña anteriormente!", "warning")
            return render_template('/login/login-view.html',title='Login')
    return render_template('/contraseña/reseteocontraseña-view.html', form=form)

if __name__=='__main__':
	app.run(debug=True,port=8000)