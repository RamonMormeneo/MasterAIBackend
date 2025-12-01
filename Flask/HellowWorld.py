# importamos la librería

from flask import Flask
# definimos la aplicación en este archivo

app = Flask(__name__)

# creamos la función que devuelve una string, 
# el decorador añade la funcion a la app en el endpoint /

@app.route('/')   
def saludar():    
    return 'Hello wolrd!!!!!'

# cuando se ejecute este codigo... ejecuta solo esto. Inicia la app y debug False en jupyter

if __name__=='__main__':    
    app.run(debug=False)    