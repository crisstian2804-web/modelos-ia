
from src.modelos.modelo_local import ModeloLocal
from src.modelos.modelo_google import ModeloGoogle
from src.modelos.modelo_groq import ModeloGroq
from src.modelos.modelo_phi4 import  ModeloPhi4
from src.modelos.promt_01 import Promt_01  
from src.modelos.promt_02 import Promt_02
from src.modelos.modelo_roles import Promt_Roles
from src.modelos.modelo_conectar import Promt_Conexion
from src.modelos.modelo_sinmemoria import ModeloSinMemoria
from src.modelos.modelo_conmemoria import ModeloConMemoria
from src.modelos.modelo_json import ModeloMemoriaJSON 
from src.modelos.modelo_persistencia_ajuste import ModeloConPersistencia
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
        print("4. Modelo Phi4 API KEY")
        print("5. Promt clasico")
        print("6. Promt 02")
        print("7. Modelo Roles")
        print("8. Modelo Conectar")
        print("9. Modelo Sin Memoria")
        print("10. Modelo Con Memoria")
        print("11. Modelo JSON")
        print("12. Modelo Persistencia Ajuste")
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
                print("respuesta del modelo groq ")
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

            elif self.opcion=="5":
                promt_01=Promt_01()
                respuesta=promt_01.generar_respuesta()
                print("respuesta del promt basico: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion=="6":
                promt_02=Promt_02()
                respuesta=promt_02.generar_respuesta()
                print("respuesta del promt 02: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion=="7":
                modelo_roles=Promt_Roles()
                respuesta=modelo_roles.generar_respuesta()
                print("respuesta del promt roles: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))

            elif self.opcion=="8":
                modelo_conectar=Promt_Conexion()
                respuesta=modelo_conectar.generar_respuesta()
                print("respuesta del promt conectar: ")
                #print(respuesta)
                self.console.print(Markdown(respuesta))


            elif self.opcion=="9":
               modelo_sinmemoria=ModeloSinMemoria()
               modelo_sinmemoria.generar_respuesta()

            elif self.opcion=="10":
                modelo_conmemoria=ModeloConMemoria()
                modelo_conmemoria.generar_respuesta()  

            elif self.opcion=="11":
                modelo_json=ModeloMemoriaJSON()
                modelo_json.generar_respuesta() 

            elif self.opcion=="12":
                modelo_persistencia=ModeloConPersistencia()
                modelo_persistencia.generar_respuesta()

            elif self.opcion=="0":
                print("Saliendo del programa...")
                break

            else:
                print("Opcion invalida , porfavor seleccione una opcion valida ")
            self.pausar()