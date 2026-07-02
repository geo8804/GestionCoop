import mysql.connector
import re, uuid
#Documentacion de python con mysql https://www.w3schools.com/python/python_mysql_getstarted.asp

#Cuando se usa clase los parametros del contructor como de cualquier funcion
#debe ponerse en el parametro la palabra reselvada self en la primera posicion
#de forma obligatoria sino le saldria un error de que le falta un parametro
class Connect:

    #Este viene siendo el constructor en python
    def __init__(self):
        self.getConfigDB()
        self.conn = mysql.connector.connect(host=self.host,user=self.user,password=self.password,database=self.database)
        self.mycursor=self.conn.cursor()

    #Esta funcion recibe dos parametro query y where.
    #Ejemplo de uso:
    #query = 'SELECT * FROM persona WHERE id in (%s,%s);
    #where(Opcional) = (8,10) => esto es una tupla en python
    def consult(self,query,where=None):
        self.mycursor.execute(query,where)
        return self.mycursor.fetchall()

    #Esta funcion recibe dos parametro query y val
    #Ejemplo de uso:
    #query = 'INSERT INTO persona(nombre, sexo) VALUES (%s, %s);
    #val = ('Karmen','F') => esto es una tupla en python
    def setQuery(self,query,val):
        self.mycursor.execute(query, val)
        self.conn.commit()
        return self.mycursor.rowcount

    #Retorna el ultimo id del insert ejecutado
    def getLastId(self):
        return self.mycursor.lastrowid

    def getConfigDB(self):
        codeMac=':'.join(re.findall('..', '%012x' % uuid.getnode()))

        if codeMac == 'db:a9:61:0c:86:c5':
            self.host='localhost'
            self.user='admin'
            self.password='123'
            self.database='personas'

        elif codeMac == '70:77:81:0a:43:d2':
            self.host='localhost'
            self.user='root'
            self.password='isoka013'
            self.database='m48g4'

        else:
            self.host='localhost'
            self.user='root'
            self.password=''
            self.database='m48g4'