
from src.modelos.modelo_local import ModeloLocal
from src.modelos.modelo_google import ModeloGoogle
from src.modelos.modelo_groq import ModeloGroq
from src.modelos.modelo_phi4 import  ModeloPhi4
import os   
from rich.console import Console
from rich.markdown import Markdown


class MenuPrincipal():
    def __init__(self):
        self.console = Console()
        self.opcion =0

    @staticmethod
    def limpiar_pantalla():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def pausar():
        input("\nPresione Enter para volver al menu...")

    def mostrar_menu(self):
        print("-------MENU PRINCIPAL--------")
        print("1. Modelo Google API KEY")
        print("2. Modelo Groq API KEY")
        print("3. Modelo Local")
        print("0. salir")

    def ejecutar_opcion(self):
        while True:
            self.limpiar_pantalla()
            self.mostrar_menu()
            self.opcion=input("Selecciona una opcion:")

            if self.opcion=="1":
                modelo_google=ModeloGoogle()
                promt=input("Ingrese su promt:")
                respuesta=modelo_google.generar_respuesta(promt)
                print("respuesta del modelo google: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion =="2":
                modelo_groq=ModeloGroq()
                promt=input("Ingrese su promt:")
                respuesta=modelo_groq.generar_respuesta(promt)
                print("respuesta del modelo groq: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion=="3":
                modelo_local=ModeloLocal()
                promt=input("Ingrese su promt:")
                respuesta=modelo_local.generar_respuesta(promt)
                print("respuesta del modelo local: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion=="4":
                modelo_=ModeloLocal()
                promt=input("Ingrese su promt:")
                respuesta=modelo_local.generar_respuesta(promt)
                print("respuesta del modelo local: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion=="0":
                print("Saliendo del programa...")
                break

            else:
                print("Opcion invalida , porfavor seleccione una opcion valida ")
            self.pausar()