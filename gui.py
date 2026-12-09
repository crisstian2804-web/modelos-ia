
import tkinter as tk
from tkinter import scrolledtext
from threading import Thread

from rag.sinrag import SinRag
from rag.cargar_documento import CargarDocumento
from rag.dividir_chunks import DividirChunks
from rag.embeddings import CompraradorEmbeddings
from rag.buscar import Buscar
from rag.rag_completo import ModeloRAG


class InterfazRAG:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema RAG - Inteligencia Artificial")
        self.ventana.geometry("1000x650")
        self.ventana.minsize(850, 550)

        self.modelo_rag = None
        self.ocupado = False

        self.crear_interfaz()

    def crear_interfaz(self):

        panel = tk.Frame(self.ventana, bg="#202938", width=250)
        panel.pack(side="left", fill="y")
        panel.pack_propagate(False)

        titulo = tk.Label(
            panel,
            text="SISTEMA RAG",
            font=("Arial", 20, "bold"),
            bg="#202938",
            fg="white"
        )
        titulo.pack(pady=25)

        opciones = [
            ("1. Modelo sin RAG", self.opcion_1),
            ("2. Cargar documentos", self.opcion_2),
            ("3. Dividir en chunks", self.opcion_3),
            ("4. Generar embeddings", self.opcion_4),
            ("5. Búsqueda semántica", self.opcion_5),
            ("6. RAG completo", self.opcion_6)
        ]

        for nombre, funcion in opciones:
            boton = tk.Button(
                panel,
                text=nombre,
                command=funcion,
                font=("Arial", 11),
                bg="#34445c",
                fg="white",
                activebackground="#4c6382",
                activeforeground="white",
                relief="flat",
                height=2
            )
            boton.pack(fill="x", padx=15, pady=7)

        contenido = tk.Frame(self.ventana, bg="#f1f3f6")
        contenido.pack(side="right", fill="both", expand=True)

        encabezado = tk.Label(
            contenido,
            text="Panel de trabajo",
            font=("Arial", 18, "bold"),
            bg="#f1f3f6",
            fg="#202938"
        )
        encabezado.pack(anchor="w", padx=20, pady=15)

        self.resultado = scrolledtext.ScrolledText(
            contenido,
            font=("Arial", 11),
            wrap="word",
            state="normal"
        )
        self.resultado.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        entrada_frame = tk.Frame(contenido, bg="#f1f3f6")
        entrada_frame.pack(fill="x", padx=20, pady=15)

        self.entrada = tk.Entry(
            entrada_frame,
            font=("Arial", 12)
        )
        self.entrada.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=8
        )

        self.boton_enviar = tk.Button(
            entrada_frame,
            text="Enviar",
            command=self.enviar_pregunta,
            bg="#2563a6",
            fg="white",
            font=("Arial", 11, "bold")
        )
        self.boton_enviar.pack(side="right", padx=8)

        self.mostrar(
            "Bienvenido al sistema RAG.\n\n"
            "Selecciona una de las seis opciones del menú.\n"
            "Para las opciones 1, 5 y 6 escribe tu pregunta "
            "en el cuadro inferior."
        )

    def mostrar(self, texto):
        self.resultado.delete("1.0", tk.END)
        self.resultado.insert(tk.END, str(texto))

    def ejecutar(self, funcion):
        if self.ocupado:
            return

        self.ocupado = True
        self.boton_enviar.config(state="disabled")
        self.mostrar("Procesando, espera un momento...")

        def trabajo():
            try:
                resultado = funcion()
                self.ventana.after(
                    0,
                    lambda resultado=resultado: self.finalizar(resultado)
                )
            except Exception as error:
                self.ventana.after(
                    0,
                    lambda error=error: self.finalizar(
                        "Ocurrió un error:\n" + str(error)
                    )
                )

        Thread(target=trabajo, daemon=True).start()

    def finalizar(self, texto):
        self.mostrar(texto)
        self.ocupado = False
        self.boton_enviar.config(state="normal")

    def obtener_pregunta(self):
        pregunta = self.entrada.get().strip()

        if not pregunta:
            self.mostrar("Primero escribe una pregunta.")
            return None

        self.entrada.delete(0, tk.END)
        return pregunta

    # OPCIÓN 1
    def opcion_1(self):
        self.mostrar(
            "OPCIÓN 1: Modelo sin conocimiento de los documentos\n\n"
            "Escribe una pregunta y presiona Enviar."
        )
        self.entrada.focus()

    # OPCIÓN 2
    def opcion_2(self):
        def tarea():
            documentos = CargarDocumento().cargar()

            texto = "DOCUMENTOS CARGADOS\n\n"
            texto += f"Total de páginas: {len(documentos)}\n\n"

            for i, documento in enumerate(documentos, start=1):
                texto += f"Página {i}: "
                texto += f"{len(documento.page_content)} caracteres\n"

            return texto

        self.ejecutar(tarea)

    # OPCIÓN 3
    def opcion_3(self):
        def tarea():
            fragmentos = DividirChunks().dividir()

            texto = "DIVISIÓN EN FRAGMENTOS\n\n"
            texto += f"Total de fragmentos: {len(fragmentos)}\n\n"

            for i, fragmento in enumerate(fragmentos):
                pagina = fragmento.metadata.get("page", 0) + 1

                texto += f"Fragmento {i}\n"
                texto += f"Página: {pagina}\n"
                texto += f"Caracteres: {len(fragmento.page_content)}\n"
                texto += fragmento.page_content[:250]
                texto += "\n\n" + "-" * 40 + "\n\n"

            return texto

        self.ejecutar(tarea)

    # OPCIÓN 4
    def opcion_4(self):
        self.ejecutar(
            lambda: CompraradorEmbeddings().comparar()
        )

    # OPCIÓN 5
    def opcion_5(self):
        self.mostrar(
            "OPCIÓN 5: Búsqueda semántica\n\n"
            "Escribe una pregunta y presiona Enviar."
        )
        self.entrada.focus()

    # OPCIÓN 6
    def opcion_6(self):
        self.mostrar(
            "OPCIÓN 6: RAG completo\n\n"
            "Escribe una pregunta sobre el reglamento y presiona Enviar."
        )
        self.entrada.focus()

    def enviar_pregunta(self):
        pregunta = self.obtener_pregunta()

        if pregunta is None:
            return

        if self.ocupado:
            return

        # Opción seleccionada
        opcion = self.opcion_actual

        if opcion == 1:
            self.ejecutar(
                lambda: SinRag().preguntar(pregunta)
            )

        elif opcion == 5:
            self.ejecutar(
                lambda: Buscar().buscar_pregunta(pregunta)
            )

        elif opcion == 6:
            def consultar():
                if self.modelo_rag is None:
                    self.modelo_rag = ModeloRAG()

                respuesta, paginas = self.modelo_rag.consultar(pregunta)

                return (
                    "RESPUESTA DEL MODELO RAG\n\n"
                    + respuesta
                    + "\n\nFuentes: páginas "
                    + ", ".join(map(str, paginas))
                )

            self.ejecutar(consultar)

        else:
            self.mostrar("Selecciona primero la opción 1, 5 o 6.")

    # Guarda qué opción se seleccionó
    def opcion_1(self):
        self.opcion_actual = 1
        self.mostrar(
            "OPCIÓN 1: Modelo sin RAG\n\n"
            "Este modelo responde sin consultar el PDF.\n"
            "Escribe tu pregunta abajo."
        )

    def opcion_5(self):
        self.opcion_actual = 5
        self.mostrar(
            "OPCIÓN 5: Búsqueda semántica\n\n"
            "Esta opción busca fragmentos relacionados "
            "con tu pregunta.\n"
            "Escribe tu pregunta abajo."
        )

    def opcion_6(self):
        self.opcion_actual = 6
        self.mostrar(
            "OPCIÓN 6: RAG completo\n\n"
            "Esta opción busca información en el PDF y "
            "después genera una respuesta.\n"
            "Escribe tu pregunta abajo."
        )
