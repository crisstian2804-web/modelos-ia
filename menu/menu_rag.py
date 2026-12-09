
from rag.sinrag import SinRag
from rag.cargar_documento import CargarDocumento
from rag.dividir_chunks import DividirChunks
from rag.embeddings import CompraradorEmbeddings
from rag.buscar import Buscar
from rag.rag_completo import ModeloRAG

class menuRag(object):
    def __init__(self):
        pass

    def display_menu(self):
        print("Rag Menu:")
        print("1. Modelo sin conocimiento de los documentos")
        print("2. Cargar documentos")
        print("3. Dividir documentos en fragmentos o chunks")
        print("4. Embedding: convertir texto en numeros")
        print("5. Almacen vectorial y busqueda semántica")
        print("6. RAG completo: recupera + genera")
        print("0. Salir")


    def handle_choice(self, choice):
        if choice == '1':
            sin_rag = SinRag()
            pregunta=""
            respuesta= sin_rag.preguntar(pregunta)
            print(respuesta)
        elif choice == '2':
            cargar_doc= CargarDocumento()
            cargar_doc.cargar()
        elif choice == '3':
            dividir_chunks= DividirChunks()
            dividir_chunks.dividir()
        elif choice == '4':
            embeddings = CompraradorEmbeddings()
            embeddings.comparar()
        elif choice == '5':
            buscar = Buscar()
            buscar.buscar()
        elif choice == '6':
            rag_completo = ModeloRAG()
            rag_completo.generar_respuesta()
        elif choice == '7':
            print("Saliendo del menú...")
            exit()
        else:
            print("Opción inválida. Por favor, elige una opción válida.")