# importación de librerías
import tkinter as tk
from tkinter import ttk
from datetime import datetime
from tkinter import messagebox

#funcion para enmascarar fecha
def enmascarar_fecha(texto):
    limpio = ''.join(filter(str.isdigit, texto))
    formato_final=""
    
    if len(limpio) >8:
        limpio = limpio[:8]
    if len(limpio) > 4:
        formato_final = f"{limpio[:2]}-{limpio[2:4]}-{limpio[4:]}"
    elif len(limpio) > 2:
        formato_final = f"{limpio[:2]}-{limpio[2:]}"
    else:
        formato_final = limpio  
    
    if fechaN.get() != formato_final:
        fechaN.delete(0, tk.END)
        fechaN.insert(0, formato_final)
        
    if len(fechaN.get()) == 10:
        fecha_actual = datetime.now().date()
        fecha_nacimiento = datetime.strptime(fechaN.get(), "%d-%m-%Y").date()
        edad=fecha_actual.year - fecha_nacimiento.year 
        edadVar.set(edad)
    else:
        edadVar.set("")
    return True

#funcion agregada 07/09/2025
def guardar_en_archivo():
    with open("paciente.txt", "w", encoding="utf-8") as archivo:
        for paciente in paciente_data:
            archivo.write(f"{paciente['Nombre']}|{paciente['Fecha de Nacimiento']}|{paciente['Edad']}|"
                    f"{paciente['Genero']}|{paciente['Grupo Sanguíneo']}|"
                    f"{paciente['Tipo de Seguro']}|{paciente['Centro Médico']}\n")

# Lista de pacientes (inicialmente vacía)
paciente_data = []
# funcion para registrar paciente
def registrarPaciente():
    # Crear un diccionario con los datos ingresados
    paciente = {
        "Nombre": nombreP.get(),
        "Fecha de Nacimiento": fechaN.get(),
        "Edad": edadVar.get(),
        "Genero": genero.get(),
        "Grupo Sanguíneo": entryGrupoSanguineo.get(),
        "Tipo de Seguro": tipo_seguro.get(),
        "Centro Médico": centro_medico.get()
    }
    
    # Agregar paciente a la lista
    paciente_data.append(paciente)
    #Linea modificada 07/09/2025
    guardar_en_archivo()
    # Recargar el Treeview
    cargar_treeview()
    
def cargar_treeview():
  # Limpiar el Treeview
  for paciente in treeview.get_children():
    treeview.delete(paciente)
    
#   # Insertar cada paciente
  for i, item in enumerate(paciente_data):
    treeview.insert(
      "", "end", iid=str(i),
      values=(
        item["Nombre"],
        item["Fecha de Nacimiento"],
        item["Edad"],
        item["Genero"],
        item["Grupo Sanguíneo"],
        item["Tipo de Seguro"],
        item["Centro Médico"]
      )
    )
#funcion agregada 07/09/2025
def cargar_desde_archivo_pacientes():
    try:
        with open("paciente.txt", "r", encoding="utf-8") as archivo:
            paciente_data.clear()
            for linea in archivo:
                datos = linea.strip().split("|")
                if len(datos) == 7:
                    paciente = {
                        "Nombre": datos[0],
                        "Fecha de Nacimiento": datos[1],
                        "Edad": datos[2],
                        "Genero": datos[3],
                        "Grupo Sanguíneo": datos[4],
                        "Tipo de Seguro": datos[5],
                        "Centro Médico": datos[6]
                    }
                    paciente_data.append(paciente)
        cargar_treeview()
    except FileNotFoundError:
        open("paciente.txt", "w", encoding="utf-8").close()
#funcion para eliminar paciente
def eliminarPaciente():
    seleccionado = treeview.selection()
    if seleccionado:
        indice = int(seleccionado[0])
        id_item = seleccionado[0]
        if messagebox.askyesno("Eliminar Paciente", f"¿Está seguro de eliminar el paciente '{treeview.item(id_item, 'values')[0]}'?"):  
            del paciente_data[indice]
            guardar_en_archivo()  # Guardar los cambios en el archivo
            cargar_treeview()
            messagebox.showinfo("Eliminar Paciente", "Paciente eliminado exitosamente.")    
    else:
        messagebox.showwarning("Eliminar Paciente", "No se ha seleccionado ningún paciente.") 
        return
def al_cambiar_pestaña(event):
    pestaña_activa = pestañas.index(pestañas.select())
    if pestaña_activa == 0:  # Pacientes
        cargar_desde_archivo_pacientes()
    elif pestaña_activa == 1:  # Doctores
        messagebox.showinfo("Información", "Funcionalidad de doctores no implementada aún.")
        #cargar_desde_archivo_doctores()
# Crear ventana principal
ventana_principal = tk.Tk()
ventana_principal.title("Libro de Pacientes y Doctores")
ventana_principal.geometry("800x600")
ventana_principal.configure(bg="blue")

# Crear contenedor Notebook (pestañas)
pestañas = ttk.Notebook(ventana_principal)

# Crear frames (uno por pestaña)
frame_pacientes = ttk.Frame(pestañas)
frame_doctores = ttk.Frame(pestañas)# importación de librerías


# Agregar pestañas al Notebook
pestañas.add(frame_pacientes, text="Pacientes")
pestañas.add(frame_doctores, text="Doctores")

# Mostrar las pestañas en la ventana
pestañas.pack(expand=True, fill="both")



# # Nombre
labelNombre=tk.Label(frame_pacientes, text="Nombre Completo:")
labelNombre.grid(row=0, column=0, sticky="w", pady=5, padx=5)
nombreP=tk.Entry(frame_pacientes)
nombreP.grid(row=0, column=1, sticky="w", pady=5, padx=5)

# Fecha de nacimiento
labelFechaN=tk.Label(frame_pacientes, text="Fecha de Nacimiento:")
labelFechaN.grid(row=1, column=0, sticky="w", pady=5, padx=5)

#llamando a la funcion de enmascarar fecha
validacion_fecha = ventana_principal.register(enmascarar_fecha)
fechaN=ttk.Entry(frame_pacientes, validate="key", validatecommand=(validacion_fecha, '%P'))
fechaN.grid(row=1, column=1, sticky="w", pady=5, padx=5)

# Edad (readonly)
labelEdad=tk.Label(frame_pacientes, text="Edad:")
labelEdad.grid(row=2, column=0, sticky="w", pady=5, padx=5)

edadVar=tk.StringVar()
edadP=tk.Entry(frame_pacientes, textvariable=edadVar, state="readonly")
edadP.grid(row=2, column=1, sticky="w", pady=5, padx=5)

# Género
labelGenero=tk.Label(frame_pacientes, text="Género:")
labelGenero.grid(row=3, column=0, sticky="w", pady=5, padx=5)
# contenedorGenero = tk.Frame(frame_pacientes)
# contenedorGenero.grid(row=3, column=1, sticky="w", padx=5)

genero=tk.StringVar()
genero.set("M")  # Valor por defecto
radioMasculino=ttk.Radiobutton(frame_pacientes, text="Masculino", variable=genero, value="M")
radioMasculino.grid(row=3, column=1, sticky="w", padx=5)
radioFemenino=ttk.Radiobutton(frame_pacientes, text="Femenino", variable=genero, value="F")
radioFemenino.grid(row=4, column=1, sticky="w", padx=5)

# Grupo sanguíneo
labelGrupoSanguineo=tk.Label(frame_pacientes, text="Grupo Sanguíneo:")
labelGrupoSanguineo.grid(row=5, column=0, sticky="w", pady=5, padx=5)
entryGrupoSanguineo=tk.Entry(frame_pacientes)
entryGrupoSanguineo.grid(row=5, column=1, sticky="w", pady=5, padx=5)

# Tipo de seguro
labelTipoSeguro=tk.Label(frame_pacientes, text="Tipo de Seguro:")
labelTipoSeguro.grid(row=6, column=0, sticky="w", pady=5, padx=5)

tipo_seguro=tk.StringVar()
tipo_seguro.set("Público")  # Valor por defecto
comboTipoSeguro=ttk.Combobox(frame_pacientes, values=["Público", "Privado", "Ninguno"], textvariable=tipo_seguro)
comboTipoSeguro.grid(row=6, column=1, sticky="w", pady=5, padx=5)

# Centro médico
labelCentroMedico=tk.Label(frame_pacientes, text="Centro de salud:")
labelCentroMedico.grid(row=7, column=0, sticky="w", pady=5, padx=5)

centro_medico=tk.StringVar()
centro_medico.set("Hospital Central")
  # Valor por defecto
comboCentroMedico=ttk.Combobox(frame_pacientes, values=["Hospital Central", "Clínica Norte", "Centro Sur"], textvariable=centro_medico)
comboCentroMedico.grid(row=7, column=1, sticky="w", pady=5, padx=5)


# Frame para los botones
btn_frame = tk.Frame(frame_pacientes)
btn_frame.grid(row=8, column=0, columnspan=2, pady=5, sticky="w")

# Botón Registrar
btn_registrar = tk.Button(btn_frame, text="Registrar", command=registrarPaciente)
btn_registrar.grid(row=0, column=0, padx=5)

# Botón Eliminar
btn_eliminar = tk.Button(btn_frame, text="Eliminar", command=eliminarPaciente)
btn_eliminar.grid(row=0, column=1, padx=5)

# Crear TreeView para mostrar pacientes
treeview = ttk.Treeview(
    frame_pacientes,
    columns=("Nombre", "FechaN", "Edad", "Genero", "GrupoS", "TipoS", "CentroM"),
    show="headings"
)

# Definir encabezados
treeview.heading("Nombre", text="Nombre Completo")
treeview.heading("FechaN", text="Fecha Nacimiento")
treeview.heading("Edad", text="Edad")
treeview.heading("Genero", text="Género")
treeview.heading("GrupoS", text="Grupo Sanguíneo")
treeview.heading("TipoS", text="Tipo Seguro")
treeview.heading("CentroM", text="Centro Médico")

# Definir anchos de columnas
treeview.column("Nombre", width=120)
treeview.column("FechaN", width=120)
treeview.column("Edad", width=50, anchor="center")
treeview.column("Genero", width=60, anchor="center")
treeview.column("GrupoS", width=100, anchor="center")
treeview.column("TipoS", width=100, anchor="center")
treeview.column("CentroM", width=120)

# Ubicar el TreeView en la cuadrícula
treeview.grid(row=7, column=0, columnspan=2, sticky="nsew", padx=5, pady=10)

# Scrollbar vertical
scroll_y = ttk.Scrollbar(frame_pacientes, orient="vertical", command=treeview.yview)
treeview.configure(yscrollcommand=scroll_y.set)
scroll_y.grid(row=7, column=2, sticky="ns")



# #para el frame doctores

# Título
titulo=tk.Label(frame_doctores, text="Registro de Doctores", bg="#e6f2ff")
titulo.grid(row=0, column=0, columnspan=2, pady=10)

# Etiquetas y widgets alineados con grid
tk.Label(frame_doctores, text="Nombre:", bg="#e6f2ff").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_nombre = tk.Entry(frame_doctores, width=30)
entry_nombre.grid(row=1, column=1, sticky="w", padx=5, pady=5)


tk.Label(frame_doctores, text="Especialidad:", bg="#e6f2ff").grid(row=2, column=0, sticky="w", padx=5, pady=5)
combo_especialidad = ttk.Combobox(frame_doctores, values=["Cardiología", "Neurología", "Pediatría", "Traumatología"], width=28)
combo_especialidad.grid(row=2, column=1, sticky="w", padx=5, pady=5)

tk.Label(frame_doctores, text="Edad:", bg="#e6f2ff").grid(row=3, column=0, sticky="w", padx=5, pady=5)
spin_edad = tk.Spinbox(frame_doctores, from_=25, to=80, width=5)
spin_edad.grid(row=3, column=1, sticky="w", padx=5, pady=5)

tk.Label(frame_doctores, text="Teléfono:", bg="#e6f2ff").grid(row=4, column=0, sticky="w", padx=5, pady=5)
entry_telefono = tk.Entry(frame_doctores, width=30)
entry_telefono.grid(row=4, column=1, sticky="w", padx=5, pady=5)

# Botones
btn_frame = tk.Frame(frame_doctores, bg="#e6f2ff")
btn_frame.grid(row=5, column=0, columnspan=2, pady=15)

tk.Button(btn_frame, text="Registrar", command="", bg="#4CAF50", fg="white", width=12).pack(side="left", padx=10)
tk.Button(btn_frame, text="Eliminar", command="", bg="#f44336", fg="white", width=12).pack(side="left", padx=10)

# Treeview
tree_frame = tk.Frame(frame_doctores)
tree_frame.grid(row=6, column=0, columnspan=2, pady=10)

doctor_tree = ttk.Treeview(tree_frame, columns=("nombre", "especialidad", "edad", "telefono"), show="headings", height=5)
doctor_tree.pack()

doctor_tree.heading("nombre", text="Nombre")
doctor_tree.heading("especialidad", text="Especialidad")
doctor_tree.heading("edad", text="Edad")
doctor_tree.heading("telefono", text="Teléfono")
# ========================
# Asociar evento de cambio de pestaña
# ========================
pestañas.bind("<<NotebookTabChanged>>", al_cambiar_pestaña)

# Iniciar bucle de la ventana
# llamada a la funcion para cargar datos desde el archivo 07/09/2025
cargar_desde_archivo_pacientes()  # Cargar datos desde el archivo al iniciar la aplicación
ventana_principal.mainloop()
