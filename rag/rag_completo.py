"""
PASO 5 - RAG completo: recuperar + generar.

Se agrega el modelo de chat a la búsqueda del paso 4:
    1. Recuperar los fragmentos más parecidos a la pregunta (paso 4).
    2. Insertarlos como contexto en una plantilla.
    3. Pedir al modelo que responda usando solo ese contexto.
    4. Mostrar las páginas de origen para poder verificar.

Qué observar:
    - Hacer la misma pregunta del paso 0 y comparar las respuestas.
    - Las fuentes permiten comprobar la respuesta en el PDF.

Experimentos:
    - Preguntar algo que NO está en el documento
      ("¿Cuánto cuesta la inscripción?"). El modelo debería decir que no
      lo encuentra. Con un modelo pequeño no siempre obedece: buen tema
      para discutir las limitaciones de RAG.
    - Escribir "contexto" antes de una pregunta para ver exactamente
      qué fragmentos recibió el modelo.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from rag.config import MODELO_CHAT, FRAGMENTOS_POR_PREGUNTA
from rag.buscar import Buscar


class ModeloRAG:
    def __init__(self):
        self.modelo = ChatOllama(
            model=MODELO_CHAT,
            temperature=0.1
        )

        search = Buscar()
        self.indice = search.obtener_indice()

        self.plantilla = ChatPromptTemplate.from_messages([
            (
                "system",
                "Eres un asistente que responde en español. "
                "Responde únicamente con la información del contexto. "
                "Si la respuesta no está en el contexto, di que no la "
                "encuentras en el documento.\n\nContexto:\n{contexto}"
            ),
            ("human", "{pregunta}")
        ])

        self.cadena = self.plantilla | self.modelo

    def recuperar(self, pregunta):
        return self.indice.similarity_search(
            pregunta,
            k=FRAGMENTOS_POR_PREGUNTA
        )

    def consultar(self, pregunta):
        fragmentos = self.recuperar(pregunta)

        contexto = "\n\n".join(
            fragmento.page_content for fragmento in fragmentos
        )

        respuesta = self.cadena.invoke({
            "contexto": contexto,
            "pregunta": pregunta
        })

        paginas = sorted({
            fragmento.metadata.get("page", 0) + 1
            for fragmento in fragmentos
        })

        return respuesta.content, paginas

    def generar_respuesta(self):
        while True:
            pregunta = input("\nUsuario: ").strip()

            if pregunta.lower() == "salir":
                break

            if not pregunta:
                continue

            try:
                respuesta, paginas = self.consultar(pregunta)
                print("\nIA:", respuesta)
                print("Fuentes: páginas", ", ".join(map(str, paginas)))

            except Exception as error:
                print("Error al consultar el modelo:", error)
