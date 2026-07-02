from flask import render_template
def run():
    return render_template('/admins/home/home-view.html',title='Home',message='Cooperativa de Ahorros, Crédito y Servicios Múltiples de los Trabajadores Independientes Ramón Vanelder Espinal')
