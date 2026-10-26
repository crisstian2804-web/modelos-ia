#pip install langchain_ollama
from langchain_ollama import ChatOllama

class ModeloLocal():
    def __init__(self):
        self.modelo = ChatOllama(model="qwen2.5:3b",temperature=0.1)

    def generar_respuesta(self, promt):
        respuesta = self.modelo.invoke(promt)
        return respuesta.text