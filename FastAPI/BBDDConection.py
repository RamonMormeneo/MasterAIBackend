# importamos librerías

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from fastapi import FastAPI, HTTPException, Query, Depends

# URI, string de conexion

URI = 'mysql+pymysql://root:password@localhost:3306/publications'

# creamos el motor de conexión y la sesión

motor = create_engine(URI)

sesion = sessionmaker(autocommit=False, autoflush=False, bind=motor)

# obtener la sesión de base de datos

def get_db():
    
    """
    Gestiona la apertura y cierre de la conexión
    y devuelve la base de datos
    """
    
    db = sesion()
    
    try:
        yield db
        
    finally:
        db.close()

# iniciamos la app de FastAPI

app = FastAPI()

# funcion para endpoint principal

@app.get('/') 
def principal():
    
    return """Esta es una API para realizar consultas de SQL con algunos endpoints predefinidos.
    
              Stores: Devuelve las primeras 5 filas de la tabla de tiendas.
              
              Authors: Devuelve las primeras 5 filas de la tabla de tiendas.
              
              Free: En este endpoint podemos realizar queries custom.
    
           """


# endpoint para obtener datos de las tiendas

@app.get('/stores/')
def tiendas(db=Depends(get_db)):
    
    # consulta de SQL
    query = text('SELECT * FROM stores LIMIT 5;')
    data = db.execute(query)
    
    # obtener filas y columnas
    filas = data.all()
    columnas = data.keys()
    
    # transformación a diccionario
    resultado = [dict(zip(columnas, fila)) for fila in filas]
    
    return resultado


# endpoint para obtener datos de los autores

@app.get('/authors/')
def autores(db=Depends(get_db)):
    
    # consulta de SQL
    query = text('SELECT * FROM authors LIMIT 5;')
    data = db.execute(query)
    
    # obtener filas y columnas
    filas = data.all()
    columnas = data.keys()
    
    # transformación a diccionario
    resultado = [dict(zip(columnas, fila)) for fila in filas]
    
    return resultado


# endpoint para realizar consultas SQL personalizadas

@app.get('/free/')
def consultas(query: str = Query(...), db=Depends(get_db)):
    
    # ejecutar la consulta personalizada
    try:
        query = text(query)
        data = db.execute(query)
        
        # Obtener filas y columnas
        filas = data.all()
        columnas = data.keys()
        
        # transformación a diccionario
        resultado = [dict(zip(columnas, fila)) for fila in filas]
        
        return resultado
    
    # si existe algún error...
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Error en la consulta: {e}')
    

import uvicorn

if __name__ == '__main__':
    uvicorn.run(app)