from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

class ModeloGoogle:
    def __init__(self):
        load_dotenv()
        self.modelo=ChatGoogleGenerativeAI(model="gemini-3.5-flash-life")

    def generar_respuesta(self,promt):
        respueta=self.modelo.invoke(promt)
        return respueta.text