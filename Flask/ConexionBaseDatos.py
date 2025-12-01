# importamos objetos de SQLAlchemy

from sqlalchemy import create_engine
from sqlalchemy import text

# URI, string de conexion

URI = f'mysql+pymysql://root:password@localhost:3306/publications'

# creación del motor de conexión con la uri

motor = create_engine(url=URI)

# creación de la conexión

conexion = motor.connect()

# definicion de la consulta

query = text('select * from stores limit 5;')

# ejecución de la consulta

data = conexion.execute(query)

filas = data.all()

columnas = data.keys()

type(filas[0])

#Creaion de API

# importamos librerias

from flask import Flask, request
import json

# iniciamos la app de Flask

app = Flask(__name__)

# funcion para endpoint principal

@app.route('/') 
def principal():
    
    return """Esta es una API para realizar consultas de SQL con algunos endpoints predefinidos.
    
              Stores: Devuelve las primeras 5 filas de la tabla de tiendas.
              
              Authors: Devuelve las primeras 5 filas de la tabla de tiendas.
              
              Free: En este endpoint podemos realizar queries custom.
    
           """

# funcion para las tiendas, endpoint stores

@app.route('/stores/') 
def tiendas():
    
    global conexion, text
    
    # consulta de SQL
    query = text('SELECT * FROM stores LIMIT 5;')
    
    # ejecutar consulta
    data = conexion.execute(query)
    
    # filas de la tabla
    filas = data.all()
    
    # columnas de la tabla
    columnas = data.keys()
    
    # transformacion a diccionario
    result = {k:tuple(v) for k,v in zip(columnas, filas)}
    
    # return en formato JSON
    return json.dumps(result)


# funcion para los autores, endpoint authors

@app.route('/authors/') 
def autores():
    
    global conexion, text
    
    # consulta de SQL
    query = text('SELECT * FROM authors LIMIT 5;')
    
    # ejecutar consulta
    data = conexion.execute(query)
    
    # filas de la tabla
    filas = data.all()
    
    # columnas de la tabla
    columnas = data.keys()
    
    # transformacion a diccionario
    result = {k:tuple(v) for k,v in zip(columnas, filas)}
    
    # return en formato JSON
    return json.dumps(result)


# funcion para las consultas, endpoint free

@app.route('/free/') 
def consultas():
    
    global conexion, text
    
    # argumento de entrada desde la URL, request.args es un diccionario
    query = request.args.get('query')
    
    # consulta de SQL
    query = text(query)
    
    # ejecutar consulta
    data = conexion.execute(query)
    
    # filas de la tabla
    filas = data.all()
    
    # columnas de la tabla
    columnas = data.keys()
    
    # transformacion a diccionario
    result = {k:tuple(v) for k,v in zip(columnas, filas)}
    
    # return en formato JSON
    return json.dumps(result)


# cuando se ejecute este codigo... ejecuta solo esto. Inicia la app y debug False en jupyter

if __name__=='__main__':    
    app.run(debug=False)  

#Resumen de codigo

# importamos librerías
from sqlalchemy import create_engine
from sqlalchemy import text
from flask import Flask, request
import json


# variables globales

# URI, string de conexion
URI = f'mysql+pymysql://root:password@localhost:3306/publications'


# creación del motor de conexión con la uri
motor = create_engine(url=URI)


# creación de la conexión
conexion = motor.connect()


# iniciamos la app de Flask
app = Flask(__name__)



# funcion para endpoint principal
@app.route('/') 
def principal():
    
    return """Esta es una API para realizar consultas de SQL con algunos endpoints predefinidos.
    
              Stores: Devuelve las primeras 5 filas de la tabla de tiendas.
              
              Authors: Devuelve las primeras 5 filas de la tabla de tiendas.
              
              Free: En este endpoint podemos realizar queries custom.
    
           """



# funcion para las tiendas, endpoint stores
@app.route('/stores/') 
def tiendas():
    
    global conexion, text
    
    # consulta de SQL
    query = text('SELECT * FROM stores LIMIT 5;')
    
    # ejecutar consulta
    data = conexion.execute(query)
    
    # filas de la tabla
    filas = data.all()
    
    # columnas de la tabla
    columnas = data.keys()
    
    # transformacion a diccionario
    result = {k:tuple(v) for k,v in zip(columnas, filas)}
    
    # return en formato JSON
    return json.dumps(result)



# funcion para los autores, endpoint authors
@app.route('/authors/') 
def autores():
    
    global conexion, text
    
    # consulta de SQL
    query = text('SELECT * FROM authors LIMIT 5;')
    
    # ejecutar consulta
    data = conexion.execute(query)
    
    # filas de la tabla
    filas = data.all()
    
    # columnas de la tabla
    columnas = data.keys()
    
    # transformacion a diccionario
    result = {k:tuple(v) for k,v in zip(columnas, filas)}
    
    # return en formato JSON
    return json.dumps(result)



# funcion para las consultas, endpoint free
@app.route('/free/') 
def consultas():
    
    global conexion, text
    
    # argumento de entrada desde la URL, request.args es un diccionario
    query = request.args.get('query')
    
    # consulta de SQL
    query = text(query)
    
    # ejecutar consulta
    data = conexion.execute(query)
    
    # filas de la tabla
    filas = data.all()
    
    # columnas de la tabla
    columnas = data.keys()
    
    # transformacion a diccionario
    result = {k:tuple(v) for k,v in zip(columnas, filas)}
    
    # return en formato JSON
    return json.dumps(result)



# cuando se ejecute este codigo... ejecuta solo esto. Inicia la app y debug False en jupyter
if __name__=='__main__':    
    app.run(debug=False) 