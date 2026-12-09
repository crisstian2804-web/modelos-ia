"""
PASO 4 - Almacén vectorial y búsqueda semántica.

Se juntan los pasos 1 a 3: cada fragmento del PDF se convierte en vector y
se guarda en un almacén vectorial (vector store). Al preguntar, la pregunta
también se convierte en vector y se buscan los fragmentos más parecidos.

Generar embeddings toma tiempo, así que el índice se guarda en
indice.json y se reutiliza en las siguientes ejecuciones (la misma idea que
historial.json en el ejemplo de memoria).

IMPORTANTE: si cambias el PDF o los valores de config.py, borra indice.json
para que se vuelva a generar.

Qué observar:
    - Todavía NO hay modelo de chat: esto es solo búsqueda.
    - El puntaje es la similitud coseno del paso 3.
    - Preguntar con otras palabras ("¿me castigan si entrego tarde?")
      encuentra el mismo fragmento: la búsqueda es por significado.

Preguntas sugeridas:
    ¿Cuántos días puedo tener una laptop?
    ¿Con cuánta anticipación reservo la GPU?
    ¿Puedo ir el domingo?
"""

from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import OllamaEmbeddings

from rag.config import (
    ARCHIVO_INDICE,
    MODELO_EMBEDDINGS,
    FRAGMENTOS_POR_PREGUNTA
)

from rag.dividir_chunks import DividirChunks


class Buscar(object):
    def __init__(self):
        self.embeddings = OllamaEmbeddings(model=MODELO_EMBEDDINGS)
        self.indice = None

    def obtener_indice(self):
        if self.indice is not None:
            return self.indice

        if ARCHIVO_INDICE.exists():
            print("Índice recuperado desde JSON.")
            self.indice = InMemoryVectorStore.load(
                str(ARCHIVO_INDICE),
                self.embeddings
            )
            return self.indice

        print("Creando índice, puede tardar unos minutos...")

        div = DividirChunks()
        fragmentos = div.dividir()

        self.indice = InMemoryVectorStore(self.embeddings)
        self.indice.add_documents(fragmentos)
        self.indice.dump(str(ARCHIVO_INDICE))

        print(f"{len(fragmentos)} fragmentos indexados y guardados.")

        return self.indice

    def buscar_pregunta(self, pregunta):
        indice = self.obtener_indice()

        resultados = indice.similarity_search_with_score(
            pregunta,
            k=FRAGMENTOS_POR_PREGUNTA
        )

        texto = f"Resultados para: {pregunta}\n\n"

        for posicion, (fragmento, puntaje) in enumerate(
            resultados, start=1
        ):
            pagina = fragmento.metadata.get("page", 0) + 1

            texto += f"Resultado {posicion}\n"
            texto += f"Similitud: {puntaje:.3f}\n"
            texto += f"Página: {pagina}\n"
            texto += fragmento.page_content
            texto += "\n\n" + "-" * 50 + "\n\n"

        return texto

    def buscar(self):
        while True:
            pregunta = input("\nBuscar (o 'salir'): ").strip()

            if pregunta.lower() == "salir":
                break

            if pregunta:
                print(self.buscar_pregunta(pregunta))
