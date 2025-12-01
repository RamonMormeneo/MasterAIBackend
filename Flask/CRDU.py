# importamos librerias

from flask import Flask, request
import json

# iniciamos la app de Flask

app = Flask(__name__)

# datos de ejemplo, lista de usuarios

usuarios = [{'id': 1, 'nombre': 'Maria', 'edad': 30},
            {'id': 2, 'nombre': 'Pepe', 'edad': 25}]

# funcion para endpoint principal

@app.route('/') 
def principal():
    
    return 'Este API realiza operaciones CRUD sobre una lista de usuarios'

# endpoint para obtener todos los usuarios (GET)

@app.route('/usuarios', methods=['GET'])
def obtener_usuarios():
    
    # devuelve el json de usuarios y estatus 200 OK
    return json.dumps(usuarios), 200

# endpoint para obtener un usuario por id (GET)

@app.route('/usuarios/<int:id>', methods=['GET'])
def obtener_usuario(id):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        # devuelve el json de usuario y estatus 200 OK
        return json.dumps(usuario), 200
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        return json.dumps({'mensaje': 'Usuario no encontrado'}), 404
    
    # endpoint para agregar un nuevo usuario (POST)

@app.route('/usuarios', methods=['POST'])
def agregar_usuario():
    
    # recibe el dato y lo convierte a json
    nuevo_usuario = request.get_json()
    
    # asigna un nuevo id
    nuevo_usuario['id'] = usuarios[-1]['id'] + 1 if usuarios else 1  
    
    # añade usuario a la lista
    usuarios.append(nuevo_usuario)
    
    # devuelve el json de usuarios y estatus 201 Created
    return json.dumps(nuevo_usuario), 201


# endpoint para actualizar un usuario por id (PUT)

@app.route('/usuarios/<int:id>', methods=['PUT'])
def actualizar_usuario(id):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    
    # si existe el usuario...
    if usuario:
        
        # recibe el dato y lo convierte a json
        datos_actualizados = request.get_json()
        
        # actualiza el usuario con los datos enviados
        usuario.update(datos_actualizados)  
        
        # devuelve el json de usuario y estatus 200 OK
        return json.dumps(usuario), 200
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        return json.dumps({'mensaje': 'Usuario no encontrado'}), 404
    

    # endpoint para eliminar un usuario por id (DELETE)

@app.route('/usuarios/<int:id>', methods=['DELETE'])
def eliminar_usuario(id):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        
        # borra el usuario de la lista
        usuarios.remove(usuario)
        
        # devuelve un json con mensaje y estatus 200 OK
        return json.dumps({'mensaje': 'Usuario eliminado'}), 200
    
    # si no existe...
    else:
        
        # devuelve un json con mensaje y estatus 404 Not Found
        return json.dumps({'mensaje': 'Usuario no encontrado'}), 404
    

# cuando se ejecute este codigo... ejecuta solo esto. Inicia la app y debug False en jupyter

if __name__=='__main__':    
    app.run(debug=False) 

#resumen de codigo
# importamos librerias
from flask import Flask, request
import json



# iniciamos la app de Flask
app = Flask(__name__)



# datos de ejemplo, lista de usuarios
usuarios = [{'id': 1, 'nombre': 'Maria', 'edad': 30},
            {'id': 2, 'nombre': 'Pepe', 'edad': 25}]



# funcion para endpoint principal
@app.route('/') 
def principal():
    
    return 'Este API realiza operaciones CRUD sobre una lista de usuarios'




# endpoint para obtener todos los usuarios (GET)
@app.route('/usuarios', methods=['GET'])
def obtener_usuarios():
    
    # devuelve el json de usuarios y estatus 200 OK
    return json.dumps(usuarios), 200



# endpoint para obtener un usuario por id (GET)
@app.route('/usuarios/<int:id>', methods=['GET'])
def obtener_usuario(id):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        # devuelve el json de usuario y estatus 200 OK
        return json.dumps(usuario), 200
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        return json.dumps({'mensaje': 'Usuario no encontrado'}), 404
    
    
    
# endpoint para agregar un nuevo usuario (POST)
@app.route('/usuarios', methods=['POST'])
def agregar_usuario():
    
    # recibe el dato y lo convierte a json
    nuevo_usuario = request.get_json()
    
    # asigna un nuevo id
    nuevo_usuario['id'] = usuarios[-1]['id'] + 1 if usuarios else 1  
    
    # añade usuario a la lista
    usuarios.append(nuevo_usuario)
    
    # devuelve el json de usuarios y estatus 201 Created
    return json.dumps(nuevo_usuario), 201   



# endpoint para actualizar un usuario por id (PUT)
@app.route('/usuarios/<int:id>', methods=['PUT'])
def actualizar_usuario(id):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    
    # si existe el usuario...
    if usuario:
        
        # recibe el dato y lo convierte a json
        datos_actualizados = request.get_json()
        
        # actualiza el usuario con los datos enviados
        usuario.update(datos_actualizados)  
        
        # devuelve el json de usuario y estatus 200 OK
        return json.dumps(usuario), 200
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        return json.dumps({'mensaje': 'Usuario no encontrado'}), 404

    
    
# endpoint para eliminar un usuario por id (DELETE)
@app.route('/usuarios/<int:id>', methods=['DELETE'])
def eliminar_usuario(id):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        
        # borra el usuario de la lista
        usuarios.remove(usuario)
        
        # devuelve un json con mensaje y estatus 200 OK
        return json.dumps({'mensaje': 'Usuario eliminado'}), 200
    
    # si no existe...
    else:
        
        # devuelve un json con mensaje y estatus 404 Not Found
        return json.dumps({'mensaje': 'Usuario no encontrado'}), 404

    
    
# cuando se ejecute este codigo... ejecuta solo esto. Inicia la app y debug False en jupyter
if __name__=='__main__':    
    app.run(debug=False) 