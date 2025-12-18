# controladores.py
# Este módulo contiene la lógica del sistema.
# Actúa como intermediario entre la interfaz (consola o GUI)
# la autenticación y los modelos (acceso a datos)

from autenticacion import autenticar_usuario, registrar_usuario
import modelos # Módulo que maneja las operaciones con la base de datos

def registrar_usuario_fl(): #Flujo de registro de usuario por consola.
                             #Solicita los datos y valida
   
    nombre_usuario = input("Nuevo usuario: ").strip() ## Solicita el nombre de usuario
    contraseña = input("Contraseña: ").strip() # Solicita la contraseña
    if registrar_usuario(nombre_usuario, contraseña): # Intenta registrar el usuario
        print("Usuario registrado correctamente.")
        return True
    else:
        print("Error: usuario puede existir o datos inválidos.")
        return False

def iniciar_sesion_fl(): # Flujo de inicio de sesión por consola.
                         #Verifica las credenciales ingresadas por el usuario.
    
    nombre_usuario = input("Usuario: ").strip() ## Solicita credenciales
    contraseña = input("Contraseña: ").strip()
    usuario = autenticar_usuario(nombre_usuario, contraseña) ## Autentica el usuario
    if usuario: #verifica al usuario
        print(f"Bienvenido {usuario['nombre_usuario']}")
    else:
        print("Credenciales inválidas.")
    return usuario

#pacientes  Flujo para crear un nuevo paciente
#en donde solicita los datos básicos y los envía al modelo
def crear_paciente_fl():
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    telefono = input("Teléfono (opcional): ").strip() or None
    email = input("Email (opcional): ").strip() or None
    notas = input("Notas (opcional): ").strip() or None
    if not nombre or not apellido: # # Validación mínima de datos obligatorios
        print("Nombre y apellido son obligatorios.")
        return None
    id_paciente = modelos.agregar_paciente(nombre, apellido, telefono, email, notas)
    print(f"Paciente creado con id {id_paciente}")
    return id_paciente

def listar_pacientes_fl(): #Muestra en pantalla la lista de pacientes registrados.
    pacientes = modelos.listar_pacientes()
    if not pacientes:
        print("No hay pacientes.")
        return
    for p in pacientes:
        print(f"{p['id']}: {p['nombre']} {p['apellido']} - {p.get('email','')}")

def eliminar_paciente_fl(): #Elimina un paciente a partir de su ID.
    try:
        id_paciente = int(input("ID paciente a eliminar: ").strip())
    except:
        print("ID inválido."); return
    ok = modelos.eliminar_paciente(id_paciente)
    print("Paciente eliminado." if ok else "Paciente no encontrado.")

#Citas
def agregar_cita_fl():
    try:
        id_paciente = int(input("ID paciente para cita: ").strip())
    except:
        print("ID inválido."); return
    paciente = modelos.obtener_paciente(id_paciente)
    if not paciente:
        print("Paciente no existe."); return
    fecha = input("Fecha (YYYY-MM-DD): ").strip()
    hora = input("Hora (HH:MM): ").strip() # Solicita datos de la cita
    motivo = input("Motivo (opcional): ").strip() or None
    doctor = input("Doctor (opcional): ").strip() or None
    notas = input("Notas (opcional): ").strip() or None
    id_cita = modelos.agregar_cita(id_paciente, fecha, hora, motivo, doctor, notas)
    print(f"Cita registrada con id {id_cita}")

def listar_citas_fl():
    try:
        id_paciente = int(input("ID paciente para ver citas: ").strip())
    except:
        print("ID inválido."); return
    citas = modelos.listar_citas_por_paciente(id_paciente)
    if not citas:
        print("No hay citas para ese paciente.")
        return
    for c in citas: #muestras las citas en pantallas
        print(f"{c['id']} - {c['fecha']} {c['hora']} - {c.get('motivo','')} - Dr: {c.get('doctor','')}")
