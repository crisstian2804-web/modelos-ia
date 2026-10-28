from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

class Promt_Roles:
    def __init__(self):
        self.modelo = ChatOllama(model="qwen2.5:3b",temperature=0.1)

    def generar_respuesta(self):
        plantilla = ChatPromptTemplate.from_messages([
            ("system",
             """
             Eres un profesor universitario de progracion.
             
             instrucciones:
             -responde siempre en español.
             -utiliza un jenguaje sencillo.
             -explica los conceptos paso a paso.
             -incluye un ejemplo en pyhon.
             -no utilices tecnisimos innecesarios.
             """
            ),
            ("human",
             "Explicame el siguiente tema:{tema}")
        ])
        mensaje = plantilla.invoke({"tema":"estructuras condicionales"})
        respuesta = self.modelo.invoke(mensaje)
        return respuesta.text