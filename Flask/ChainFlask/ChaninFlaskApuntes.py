# primero cargamos la API KEY de OpenAI

from dotenv import load_dotenv 
import os

# carga de variables de entorno
load_dotenv()


# api key openai, nombre que tiene por defecto en LangChain
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# preparamos el prompt

from langchain_core.prompts import ChatPromptTemplate


prompt = ChatPromptTemplate.from_messages([
    
    ('system', '''Eres un historiador muy erudito que ofrece respuestas precisas y 
                  elocuentes a preguntas históricas y que responde en castellano.'''),
    
    ('human', '{pregunta}')
    
])

# iniciamos el modelo llm

from langchain_openai import ChatOpenAI

modelo = ChatOpenAI(model='gpt-3.5-turbo', temperature=0)

# parser de salida, transforma la salida a string

from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()

# creamos la cadena con lcel

cadena = prompt | modelo | parser

# llamada a la cadena

pregunta = '¿Cuales son las 7 maravillas del mundo?'

respuesta = cadena.invoke({'pregunta': pregunta})

# llamada a la cadena

pregunta = '¿Cuales son las 7 maravillas del mundo?'

respuesta = cadena.invoke({'pregunta': pregunta})

# importamos librerías

from dotenv import load_dotenv 
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser



# carga de variables de entorno
load_dotenv()

# api key openai, nombre que tiene por defecto en LangChain
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')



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

cadena_llm(pregunta)

