# importamos librerias
from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv 
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser



# carga de variables de entorno
load_dotenv()

# api key openai, nombre que tiene por defecto en LangChain
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')


# iniciamos la aplicacion
app = Flask(__name__)

# almacén temporal de mensajes, en memoria
mensajes = []


# funcion del modelo
def cadena_llm(pregunta:str) -> str:
    
    """
    Esta función es para el uso de un LLM con una cadena sencilla:
    
    Params:
    pregunta: str, inoput del usuario
    
    Return:
    string, devuelve la pregunta del modelo
    """
    
    global OPENAI_API_KEY
    
    # preparamos el prompt
    prompt = ChatPromptTemplate.from_messages([

        ('system', '''Eres un historiador muy erudito que ofrece respuestas precisas y 
                      elocuentes a preguntas históricas y que responde en castellano.'''),

        ('human', '{pregunta}')

    ])


    # iniciamos el modelo llm
    modelo = ChatOpenAI(model='gpt-3.5-turbo', temperature=0)

    # parser de salida, transforma la salida a string
    parser = StrOutputParser()
    
    # creamos la cadena con lcel
    cadena = prompt | modelo | parser
    
    # llamada a la cadena
    respuesta = cadena.invoke({'pregunta': pregunta})
    
    return respuesta



# ruta principal que muestra el chat
@app.route('/', methods=['GET', 'POST'])
def chat():
    
    global cadena_llm
    
    # si el metodo es POST..
    if request.method == 'POST':
        
        # se obtiene el mensaje
        mensaje = request.form.get('mensaje')
        
        # respuesta del LLM
        respuesta = cadena_llm(mensaje)
        
        # se añade a la lista
        mensajes.append({'nombre': 'Tu', 'mensaje': mensaje})
        mensajes.append({'nombre': 'Bot', 'mensaje': respuesta})
        
        # redirige para evitar reenviar el formulario
        return redirect(url_for('chat'))  
    
    # renderiza el html
    return render_template('chat.html', mensajes=mensajes)


if __name__ == '__main__':
    app.run(debug=False, port=5001)
