
# importamos librerias

from flask import Flask, render_template, request, redirect, url_for

# iniciamos la aplicacion

app = Flask(__name__)

# almacén temporal de mensajes, en memoria

mensajes = []

# ruta principal que muestra el chat

@app.route('/', methods=['GET', 'POST'])
def chat():
    
    # si el metodo es POST..
    if request.method == 'POST':
        
        # se obtiene el mensaje
        mensaje = request.form.get('mensaje')
        
        # se añade a la lista
        mensajes.append({'nombre': 'Tu', 'mensaje': mensaje})
        
        # redirige para evitar reenviar el formulario
        return redirect(url_for('chat'))  
    
    # renderiza el html
    return render_template('chat.html', mensajes=mensajes)

# cuando se ejecute este codigo... ejecuta solo esto. Inicia la app y debug False en jupyter

if __name__=='__main__':    
    app.run(debug=False) 