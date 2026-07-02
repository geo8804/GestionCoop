from flask import session

def setSession(name,data):
    session[name]=data

def getSession(name):
    result=False
    if name in session:
        result=session[name]

    return result

def destroySession(name):
    if name in session:
        session.pop(name)