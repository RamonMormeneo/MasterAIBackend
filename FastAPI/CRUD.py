# importamos librerías

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# iniciamos la app de FastAPI

app = FastAPI()

# datos de ejemplo, lista de usuarios

usuarios = [{'id': 1, 'nombre': 'Maria', 'edad': 30},
            {'id': 2, 'nombre': 'Pepe', 'edad': 25}]

# estas clases sirven para validación de usuarios

class Usuario(BaseModel):
    nombre: str
    edad: int

        
class UsuarioConID(Usuario):
    id: int

# endpoint principal

@app.get('/') 
async def principal():
    
    return 'Este API realiza operaciones CRUD sobre una lista de usuarios'

# endpoint para obtener todos los usuarios (GET)

@app.get('/usuarios', response_model=List[UsuarioConID])
async def obtener_usuarios():
    
    # devuelve el json de usuarios
    return usuarios

# endpoint para obtener un usuario por ID (GET)

@app.get('/usuarios/{id}', response_model=UsuarioConID)
async def obtener_usuario(id: int):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        # devuelve el json de usuario
        return usuario
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        raise HTTPException(status_code=404, detail='Usuario no encontrado')
    

# endpoint para agregar un nuevo usuario (POST)

@app.post('/usuarios', response_model=UsuarioConID, status_code=201)
async def agregar_usuario(nuevo_usuario: Usuario):
    
    # asigna un nuevo id
    nuevo_id = usuarios[-1]['id'] + 1 if usuarios else 1
    
    # crea el diccionario del nuevo usuario
    usuario_con_id = nuevo_usuario.dict()
    usuario_con_id['id'] = nuevo_id
    
    # añade usuario a la lista
    usuarios.append(usuario_con_id)
    
    # devuelve el json del nuevo usuarios y estatus 201 Created
    return usuario_con_id


# endpoint para actualizar un usuario por ID (PUT)

@app.put('/usuarios/{id}', response_model=UsuarioConID)
async def actualizar_usuario(id: int, datos_actualizados: Usuario):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        
        # actualiza el usuario con los datos enviados
        usuario.update(datos_actualizados.dict())
        
        # devuelve el json de usuario
        return usuario
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        raise HTTPException(status_code=404, detail='Usuario no encontrado')


# endpoint para eliminar un usuario por ID (DELETE)

@app.delete('/usuarios/{id}', status_code=200)
async def eliminar_usuario(id: int):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        # borra el usuario de la lista
        usuarios.remove(usuario)
        
        # devuelve un json con mensaje y estatus 200 OK
        return {'mensaje': 'Usuario eliminado'}
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        raise HTTPException(status_code=404, detail='Usuario no encontrado')
    

# ejecutar la app

import uvicorn

if __name__ == '__main__':
    uvicorn.run(app)


#Resumen de codigo

# importamos librerías
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional


# iniciamos la app de FastAPI
app = FastAPI()


# datos de ejemplo, lista de usuarios
usuarios = [{'id': 1, 'nombre': 'Maria', 'edad': 30},
            {'id': 2, 'nombre': 'Pepe', 'edad': 25}]



# estas clases sirven para validación de usuarios
class Usuario(BaseModel):
    nombre: str
    edad: int

        
class UsuarioConID(Usuario):
    id: int
        
        
        
# endpoint principal
@app.get('/') 
def principal():
    
    return 'Este API realiza operaciones CRUD sobre una lista de usuarios'



# endpoint para obtener todos los usuarios (GET)
@app.get('/usuarios', response_model=List[UsuarioConID])
def obtener_usuarios():
    
    # devuelve el json de usuarios
    return usuarios



# endpoint para obtener un usuario por ID (GET)
@app.get('/usuarios/{id}', response_model=UsuarioConID)
def obtener_usuario(id: int):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        # devuelve el json de usuario
        return usuario
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        raise HTTPException(status_code=404, detail='Usuario no encontrado')
        
        
        
        
# endpoint para agregar un nuevo usuario (POST)
@app.post('/usuarios', response_model=UsuarioConID, status_code=201)
async def agregar_usuario(nuevo_usuario: Usuario):
    
    # asigna un nuevo id
    nuevo_id = usuarios[-1]['id'] + 1 if usuarios else 1
    
    # crea el diccionario del nuevo usuario
    usuario_con_id = nuevo_usuario.dict()
    usuario_con_id['id'] = nuevo_id
    
    # añade usuario a la lista
    usuarios.append(usuario_con_id)
    
    # devuelve el json del nuevo usuarios y estatus 201 Created
    return usuario_con_id



# endpoint para actualizar un usuario por ID (PUT)
@app.put('/usuarios/{id}', response_model=UsuarioConID)
async def actualizar_usuario(id: int, datos_actualizados: Usuario):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        
        # actualiza el usuario con los datos enviados
        usuario.update(datos_actualizados.dict())
        
        # devuelve el json de usuario
        return usuario
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        raise HTTPException(status_code=404, detail='Usuario no encontrado')

        
        
# endpoint para eliminar un usuario por ID (DELETE)
@app.delete('/usuarios/{id}', status_code=200)
async def eliminar_usuario(id: int):
    
    # filtra el usuario segun id, None si no existe
    usuario = next((u for u in usuarios if u['id'] == id), None)
    
    # si existe el usuario...
    if usuario:
        # borra el usuario de la lista
        usuarios.remove(usuario)
        
        # devuelve un json con mensaje y estatus 200 OK
        return {'mensaje': 'Usuario eliminado'}
    
    # si no existe...
    else:
        # devuelve un json con mensaje y estatus 404 Not Found
        raise HTTPException(status_code=404, detail='Usuario no encontrado')