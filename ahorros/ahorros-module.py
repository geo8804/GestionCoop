from flask import render_template
import database

def run():
    return render_template('/ahorros/ahorros-view.html')
