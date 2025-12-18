# interfaz_consola.py
# Interfaz por consola que usa controladores para las operaciones
# en este módulo implementa la interfaz de usuario por consola
# Se comunica con el sistema únicamente a través de los controladores

import controladores 
from base_de_datos import iniciar_db #incializacion de la BD

#Ejecuta el menú inicial del sistema por consola.
#Permite registrar usuarios, iniciar sesión o salir.
def ejecutar_consola():
    """
    Ejecuta el menú principal por consola.
    """
    iniciar_db()  # Asegura que la BD existe
    print("=== GESTOR DE PACIENTES Y CITAS MÉDICAS ===")

    while True: #Bucle principal del menu inicial
        print("\n1. Registrar usuario")
        print("2. Iniciar sesión")
        print("0. Salir")
        op = input("Opción: ")

        if op == "1": ## Llama al controlador para registrar un usuario
            controladores.registrar_usuario_fl()
        elif op == "2": # # Llama al controlador para iniciar sesión
            usuario = controladores.iniciar_sesion_fl()
            if usuario: ## Si el login fue exitoso, se muestra el menú principal
                menu_principal()
        elif op == "0":
            print("Saliendo..."); break
        else:
            print("Opción inválida.")

def menu_principal(): #Muestra el menú principal luego de iniciar sesión.
                        #Permite gestionar pacientes y citas médicas.
   
    while True: #bucle del menu principal
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Agregar paciente")
        print("2. Listar pacientes")
        print("3. Eliminar paciente")
        print("4. Registrar cita médica")
        print("5. Ver citas de paciente")
        print("0. Cerrar sesión")
        op = input("Opción: ")

        if op == "1":
            controladores.crear_paciente_fl()
        elif op == "2":
            controladores.listar_pacientes_fl()
        elif op == "3":
            controladores.eliminar_paciente_fl()
        elif op == "4":
            controladores.agregar_cita_fl()
        elif op == "5":
            controladores.listar_citas_fl()
        elif op == "0":
            print("Cerrando sesión..."); break
        else:
            print("Opción inválida.")
