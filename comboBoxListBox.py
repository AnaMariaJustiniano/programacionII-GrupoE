import tkinter as tk
from tkinter import ttk, messagebox

def registrar():
    nombre = entryNombre.get()
    edad = entryEdad.get()
    enfermedad = comboEnfermedad.get()
    sintomas = listboxSintomas.get(tk.ACTIVE)

    if not nombre or not edad:
        messagebox.showwarning("Advertencia", "Debe llenar todos los campos")
        return
    
    messagebox.showinfo("Registro Exitoso", 
                        f"Paciente: {nombre}\nEdad: {edad}\n"
                        f"Enfermedad: {enfermedad}\nSíntoma principal: {sintomas}")

# Ventana principal
ventana = tk.Tk()
ventana.title("Registro de Pacientes - Biomedicina")
ventana.geometry("450x350")

# Etiqueta y entrada de Nombre
tk.Label(ventana, text="Nombre:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entryNombre = tk.Entry(ventana, width=30)
entryNombre.grid(row=0, column=1, padx=10, pady=5)

# Etiqueta y entrada de Edad
tk.Label(ventana, text="Edad:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entryEdad = tk.Entry(ventana, width=10)
entryEdad.grid(row=1, column=1, padx=10, pady=5, sticky="w")

# Combobox para Enfermedades
tk.Label(ventana, text="Enfermedad:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
comboEnfermedad = ttk.Combobox(ventana, values=["Hipertensión", "Diabetes", "Asma", "Otro"])
comboEnfermedad.grid(row=2, column=1, padx=10, pady=5)
comboEnfermedad.current(0)

# Listbox para Síntomas
tk.Label(ventana, text="Síntomas:").grid(row=3, column=0, padx=10, pady=5, sticky="nw")
listboxSintomas = tk.Listbox(ventana, height=5, selectmode=tk.SINGLE)
listboxSintomas.grid(row=3, column=1, padx=10, pady=5)

# Agregamos algunos síntomas al Listbox
sintomas = ["Dolor de cabeza", "Fiebre", "Tos", "Fatiga", "Dificultad al respirar"]
for s in sintomas:
    listboxSintomas.insert(tk.END, s)

# Botón de registrar
btnRegistrar = tk.Button(ventana, text="Registrar", command=registrar)
btnRegistrar.grid(row=4, column=0, columnspan=2, pady=15)

ventana.mainloop()
