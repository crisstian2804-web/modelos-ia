
from langchain_ollama import ChatOllama

class ModeloPhi4():
    def __init__(self):
        self.modelo = ChatOllama(model="phi4-mini", temperature=0.1)

    def generar_respuesta(self, promt):
        respuesta = self.modelo.invoke(promt)
        return respuesta.text
