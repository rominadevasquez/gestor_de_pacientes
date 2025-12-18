# modelos.py
# Operaciones CRUD para pacientes y citas

from base_de_datos import obtener_conexion

#  PACIENTES 
def agregar_paciente(nombre, apellido, telefono=None, email=None, notas=None):
    """
    Agrega un paciente y devuelve su id.
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO pacientes (nombre, apellido, telefono, email, notas)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, apellido, telefono, email, notas))
    conn.commit()
    id_paciente = cur.lastrowid
    conn.close()
    return id_paciente

def listar_pacientes():
    """
    Devuelve lista de diccionarios con pacientes.
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pacientes ORDER BY apellido, nombre")
    filas = cur.fetchall()
    conn.close()
    return [dict(f) for f in filas]

def obtener_paciente(id_paciente):
    """
    Obtiene un paciente por ID o None si no existe.
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pacientes WHERE id = ?", (id_paciente,))
    fila = cur.fetchone()
    conn.close()
    return dict(fila) if fila else None

def editar_paciente(id_paciente, **campos):
    """
    Edita campos permitidos de un paciente.
    """
    permitidos = ('nombre', 'apellido', 'telefono', 'email', 'notas')
    actualizaciones = []
    valores = []
    for campo, valor in campos.items():
        if campo in permitidos:
            actualizaciones.append(f"{campo} = ?")
            valores.append(valor)
    if not actualizaciones:
        return False
    valores.append(id_paciente)
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute(f"UPDATE pacientes SET {', '.join(actualizaciones)} WHERE id = ?", valores)
    conn.commit()
    ok = cur.rowcount > 0
    conn.close()
    return ok

def eliminar_paciente(id_paciente):
    """
    Elimina un paciente (y sus citas por ON DELETE CASCADE).
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("DELETE FROM pacientes WHERE id = ?", (id_paciente,))
    conn.commit()
    ok = cur.rowcount > 0
    conn.close()
    return ok

# CITAS 
def agregar_cita(id_paciente, fecha, hora, motivo=None, doctor=None, notas=None):
    """
    Agrega una cita para un paciente y devuelve su id.
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO citas (paciente_id, fecha, hora, motivo, doctor, notas)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (id_paciente, fecha, hora, motivo, doctor, notas))
    conn.commit()
    id_cita = cur.lastrowid
    conn.close()
    return id_cita

def listar_citas_por_paciente(id_paciente):
    """
    Lista citas de un paciente ordenadas por fecha descendente.
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("SELECT * FROM citas WHERE paciente_id = ? ORDER BY fecha DESC, hora DESC", (id_paciente,))
    filas = cur.fetchall()
    conn.close()
    return [dict(f) for f in filas]

def listar_citas_entre_fechas(fecha_inicio, fecha_fin):
    """
    Lista citas entre dos fechas (inclusive).
    """
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute("SELECT * FROM citas WHERE fecha BETWEEN ? AND ? ORDER BY fecha, hora", (fecha_inicio, fecha_fin))
    filas = cur.fetchall()
    conn.close()
    return [dict(f) for f in filas]
