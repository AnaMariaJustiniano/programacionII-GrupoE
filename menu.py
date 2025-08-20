import tkinter as tk
from tkinter import messagebox, ttk
ventanaPrincipal = tk.Tk()
ventanaPrincipal.title("Sistema de Registro de Pacientes")
ventanaPrincipal.geometry("400x300")
ventanaPrincipal.configure(bg="lightblue")
def nuevo_paciente():
    ventanaRegistro = tk.Toplevel(ventanaPrincipal)
    ventanaRegistro.title("Registro de Paciente")
    ventanaRegistro.geometry("420x360")
    ventanaRegistro.configure(bg="lightblue")

    # ---------- Nombre ----------
    nombreLabel = tk.Label(ventanaRegistro, text="Nombre:", bg="lightblue")
    nombreLabel.grid(row=0, column=0, padx=10, pady=5, sticky="w")

    entryNombre = tk.Entry(ventanaRegistro)
    entryNombre.grid(row=0, column=1, padx=10, pady=5, sticky="we")

    # # ---------- Dirección ----------
    direccionLabel = tk.Label(ventanaRegistro, text="Dirección:", bg="lightblue")
    direccionLabel.grid(row=1, column=0, padx=10, pady=5, sticky="w")

    entryDireccion = tk.Entry(ventanaRegistro)
    entryDireccion.grid(row=1, column=1, padx=10, pady=5, sticky="we")

    # # ---------- Teléfono ----------
    telefonoLabel = tk.Label(ventanaRegistro, text="Teléfono:", bg="lightblue")
    telefonoLabel.grid(row=2, column=0, padx=10, pady=5, sticky="w")

    entryTelefono = tk.Entry(ventanaRegistro)
    entryTelefono.grid(row=2, column=1, padx=10, pady=5, sticky="we")

    # ---------- Sexo (Radiobutton) ----------
    sexoLabel = tk.Label(ventanaRegistro, text="Sexo:", bg="lightblue")
    sexoLabel.grid(row=3, column=0, padx=10, pady=5, sticky="w")

    sexo = tk.StringVar(value="Masculino")

    rbMasculino = tk.Radiobutton(
        ventanaRegistro, text="Masculino", variable=sexo, value="Masculino", bg="lightblue"
    )
    rbMasculino.grid(row=3, column=1, sticky="w")

    rbFemenino = tk.Radiobutton(
        ventanaRegistro, text="Femenino", variable=sexo, value="Femenino", bg="lightblue"
    )
    rbFemenino.grid(row=4, column=1, sticky="w")

    # ---------- Enfermedades base (Checkbutton) ----------
    enfLabel = tk.Label(ventanaRegistro, text="Enfermedades base:", bg="lightblue")
    enfLabel.grid(row=5, column=0, padx=10, pady=5, sticky="w")

    diabetes = tk.BooleanVar()
    hipertension = tk.BooleanVar()
    asma = tk.BooleanVar()

    cbDiabetes = tk.Checkbutton(ventanaRegistro, text="Diabetes", variable=diabetes, bg="lightblue")
    cbDiabetes.grid(row=5, column=1, sticky="w")

    cbHipertension = tk.Checkbutton(ventanaRegistro, text="Hipertensión", variable=hipertension, bg="lightblue")
    cbHipertension.grid(row=6, column=1, sticky="w")

    cbAsma = tk.Checkbutton(ventanaRegistro, text="Asma", variable=asma, bg="lightblue")
    cbAsma.grid(row=7, column=1, sticky="w")

    # Hacer que la columna 1 se expanda si redimensionas
    ventanaRegistro.columnconfigure(1, weight=1)

    # ---------- Acción: registrar datos ----------
    def registrarDatos():
        enfermedades = []
        if diabetes.get():
            enfermedades.append("Diabetes")
        if hipertension.get():
            enfermedades.append("Hipertensión")
        if asma.get():
            enfermedades.append("Asma")

    # # Versión con if-else normal
        if len(enfermedades) > 0:
            enfermedadesTexto = ', '.join(enfermedades)
        else:
            enfermedadesTexto = 'Ninguna'

        info = (
            f"Nombre: {entryNombre.get()}\n"
            f"Dirección: {entryDireccion.get()}\n"
            f"Teléfono: {entryTelefono.get()}\n"
            f"Sexo: {sexo.get()}\n"
            f"Enfermedades: {enfermedadesTexto}"
        )
        messagebox.showinfo("Datos Registrados", info)
        ventanaRegistro.destroy()  # Cierra la ventana tras el mensaje

    btnRegistrar = tk.Button(ventanaRegistro, text="Datos Registrados", command=registrarDatos)
    btnRegistrar.grid(row=9, column=0, columnspan=2, pady=15)
def buscarPaciente():
    messagebox.showinfo("Buscar Paciente", "Aquí iría la búsqueda de pacientes")
def eliminar_paciente():
    messagebox.showinfo("Eliminar Paciente", "Aquí iría la eliminacion de pacientes")
def nuevoDoctor():
    messagebox.showinfo("Nuevo Doctor")
def buscarDoctor():
    messagebox.showinfo("Buscar doctor")
def eliminarDoctor():
    messagebox.showinfo("Eliminar doctor")
#  Barra de menú
barraMenu = tk.Menu(ventanaPrincipal)
ventanaPrincipal.configure(menu=barraMenu)

# #Menú Pacientes
menuPacientes = tk.Menu(barraMenu, tearoff=0)
barraMenu.add_cascade(label="Pacientes", menu=menuPacientes)
menuPacientes.add_command(label="Nuevo Paciente", command=nuevo_paciente)
# menuPacientes.add_command(label="Buscar Paciente", command=buscar_paciente)
menuPacientes.add_command(label="Buscar Paciente", command=buscarPaciente)
menuPacientes.add_command(label="Eliminar Paciente", command=lambda: print("eliminar Paciente"))
menuPacientes.add_separator()
menuPacientes.add_command(label="Salir", command=ventanaPrincipal.quit)

#Menú Doctores
menuDoctores=tk.Menu(barraMenu, tearoff=0)
barraMenu.add_cascade(label="Doctores", menu=menuDoctores)
menuDoctores.add_command(label="Nuevo doctor", command=nuevoDoctor)
menuDoctores.add_command(label="Buscar Doctor", command=buscarDoctor)
menuDoctores.add_command(label="Eliminar doctor", command=eliminarDoctor)
menuDoctores.add_separator()
menuDoctores.add_command(label="Salir", command=ventanaPrincipal.quit)


# Menú Ayuda
menuAyuda = tk.Menu(barraMenu, tearoff=0)
barraMenu.add_cascade(label="Ayuda", menu=menuAyuda)
menuAyuda.add_command(label="Acerca de", command=lambda: messagebox.showinfo("Acerca de", "Versión 1.0 - Sistema Biomedicina"))

ventanaPrincipal.mainloop()