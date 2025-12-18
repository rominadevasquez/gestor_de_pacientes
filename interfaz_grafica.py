# interfaz_grafica.py
# Interfaz gráfica con Tkinter (ventana para gestionar pacientes y citas).

import tkinter as tk
from tkinter import messagebox, simpledialog
import autenticacion, modelos, base_de_datos

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestor de Pacientes y Citas Médicas")
        self.geometry("900x520")
        self.usuario_actual = None
        base_de_datos.iniciar_db()
        self.construir_login()

    def construir_login(self):
        # Limpia la ventana
        for w in self.winfo_children(): w.destroy()

        frame = tk.Frame(self)
        frame.pack(pady=20)

        tk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky="e")
        entry_usuario = tk.Entry(frame); entry_usuario.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(frame, text="Contraseña:").grid(row=1, column=0, sticky="e")
        entry_contraseña = tk.Entry(frame, show="*"); entry_contraseña.grid(row=1, column=1, padx=5, pady=5)

        def hacer_login():
            usuario = autenticacion.autenticar_usuario(entry_usuario.get(), entry_contraseña.get())
            if usuario:
                self.usuario_actual = usuario
                self.construir_principal()
            else:
                messagebox.showerror("Error", "Credenciales inválidas")

        tk.Button(frame, text="Iniciar sesión", command=hacer_login).grid(row=2, column=0, columnspan=2, pady=10)

        def hacer_registro():
            nombre_usuario = simpledialog.askstring("Registrar", "Usuario:")
            contraseña = simpledialog.askstring("Registrar", "Contraseña:", show="*")
            if not nombre_usuario or not contraseña:
                return
            ok = autenticacion.registrar_usuario(nombre_usuario, contraseña)
            if ok:
                messagebox.showinfo("OK", "Usuario registrado")
            else:
                messagebox.showerror("Error", "No se pudo registrar (usuario puede existir)")

        tk.Button(frame, text="Registrar", command=hacer_registro).grid(row=3, column=0, columnspan=2)

    def construir_principal(self):
        # Limpia la ventana
        for w in self.winfo_children(): w.destroy()

        top = tk.Frame(self); top.pack(fill="x", pady=5)
        tk.Label(top, text=f"Usuario: {self.usuario_actual['nombre_usuario']}", font=("Arial", 12, "bold")).pack(side="left", padx=10)
        tk.Button(top, text="Cerrar sesión", command=self.construir_login).pack(side="right", padx=10)

        # Panel izquierdo: pacientes
        izquierda = tk.Frame(self); izquierda.pack(side="left", fill="y", padx=10, pady=10)
        tk.Label(izquierda, text="Pacientes", font=("Arial", 11, "bold")).pack()
        self.lista_pacientes = tk.Listbox(izquierda, width=40, height=22)
        self.lista_pacientes.pack(pady=5)
        botones = tk.Frame(izquierda); botones.pack()
        tk.Button(botones, text="Refrescar", command=self.refrescar_pacientes).grid(row=0, column=0, padx=2)
        tk.Button(botones, text="Agregar", command=self.agregar_paciente).grid(row=0, column=1, padx=2)
        tk.Button(botones, text="Editar", command=self.editar_paciente).grid(row=0, column=2, padx=2)
        tk.Button(botones, text="Eliminar", command=self.eliminar_paciente).grid(row=0, column=3, padx=2)

        # Panel derecho: citas
        derecha = tk.Frame(self); derecha.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        tk.Label(derecha, text="Citas (paciente seleccionado)", font=("Arial", 11, "bold")).pack()
        self.lista_citas = tk.Listbox(derecha, width=70, height=18)
        self.lista_citas.pack(pady=5)
        botones_c = tk.Frame(derecha); botones_c.pack()
        tk.Button(botones_c, text="Registrar cita", command=self.agregar_cita).grid(row=0, column=0, padx=4)
        tk.Button(botones_c, text="Ver citas", command=self.refrescar_citas).grid(row=0, column=1, padx=4)

        # Inicializa la lista de pacientes
        self.refrescar_pacientes()
        # Bind para actualizar citas al seleccionar paciente
        self.lista_pacientes.bind("<<ListboxSelect>>", lambda e: self.refrescar_citas())

    # --- Métodos pacientes ---
    def refrescar_pacientes(self):
        self.lista_pacientes.delete(0, tk.END)
        for p in modelos.listar_pacientes():
            self.lista_pacientes.insert(tk.END, f"{p['id']} - {p['nombre']} {p['apellido']}")

    def obtener_id_paciente_seleccionado(self):
        sel = self.lista_pacientes.curselection()
        if not sel:
            return None
        item = self.lista_pacientes.get(sel[0])
        return int(item.split(" - ")[0])

    def agregar_paciente(self):
        nombre = simpledialog.askstring("Paciente", "Nombre:")
        apellido = simpledialog.askstring("Paciente", "Apellido:")
        telefono = simpledialog.askstring("Paciente", "Teléfono (opcional):")
        email = simpledialog.askstring("Paciente", "Email (opcional):")
        notas = simpledialog.askstring("Paciente", "Notas (opcional):")
        if nombre and apellido:
            modelos.agregar_paciente(nombre, apellido, telefono, email, notas)
            self.refrescar_pacientes()
        else:
            messagebox.showerror("Error", "Nombre y apellido son obligatorios.")

    def editar_paciente(self):
        id_p = self.obtener_id_paciente_seleccionado()
        if not id_p:
            messagebox.showwarning("Aviso", "Seleccione un paciente.")
            return
        p = modelos.obtener_paciente(id_p)
        if not p:
            messagebox.showerror("Error", "Paciente no encontrado.")
            return
        nombre = simpledialog.askstring("Editar", "Nombre:", initialvalue=p['nombre'])
        apellido = simpledialog.askstring("Editar", "Apellido:", initialvalue=p['apellido'])
        telefono = simpledialog.askstring("Editar", "Teléfono:", initialvalue=p.get('telefono',''))
        email = simpledialog.askstring("Editar", "Email:", initialvalue=p.get('email',''))
        notas = simpledialog.askstring("Editar", "Notas:", initialvalue=p.get('notas',''))
        if nombre and apellido:
            modelos.editar_paciente(id_p, nombre=nombre, apellido=apellido, telefono=telefono, email=email, notas=notas)
            self.refrescar_pacientes()
        else:
            messagebox.showerror("Error", "Nombre y apellido son obligatorios.")

    def eliminar_paciente(self):
        id_p = self.obtener_id_paciente_seleccionado()
        if not id_p:
            messagebox.showwarning("Aviso", "Seleccione un paciente.")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar paciente y sus citas?"):
            modelos.eliminar_paciente(id_p)
            self.refrescar_pacientes()
            self.lista_citas.delete(0, tk.END)

    # --- Métodos citas ---
    def refrescar_citas(self):
        self.lista_citas.delete(0, tk.END)
        id_p = self.obtener_id_paciente_seleccionado()
        if not id_p:
            return
        citas = modelos.listar_citas_por_paciente(id_p)
        for c in citas:
            self.lista_citas.insert(tk.END, f"{c['id']} - {c['fecha']} {c['hora']} - {c.get('motivo','')} - Dr: {c.get('doctor','')}")

    def agregar_cita(self):
        id_p = self.obtener_id_paciente_seleccionado()
        if not id_p:
            messagebox.showwarning("Aviso", "Seleccione un paciente para registrar la cita.")
            return
        fecha = simpledialog.askstring("Cita", "Fecha (YYYY-MM-DD):")
        hora = simpledialog.askstring("Cita", "Hora (HH:MM):")
        motivo = simpledialog.askstring("Cita", "Motivo (opcional):")
        doctor = simpledialog.askstring("Cita", "Doctor (opcional):")
        notas = simpledialog.askstring("Cita", "Notas (opcional):")
        if fecha and hora:
            modelos.agregar_cita(id_p, fecha, hora, motivo, doctor, notas)
            self.refrescar_citas()
        else:
            messagebox.showerror("Error", "Fecha y hora son obligatorias.")
