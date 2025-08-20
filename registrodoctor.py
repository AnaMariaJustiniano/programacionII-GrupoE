import tkinter as tk
from tkinter import messagebox

def registrar_doctor():
    nombre = entryNombre.get()
    direccion = entryDireccion.get()
    telefono = entryTelefono.get()
    especialidad = especialidad_var.get()
    disponibilidad = disponibilidad_var.get()

    info = (
        f"Nombre: {nombre}\n"
        f"Dirección: {direccion}\n"
        f"Teléfono: {telefono}\n"
        f"Especialidad: {especialidad}\n"
        f"Disponibilidad: {disponibilidad}"
    )
    messagebox.showinfo("Datos del Doctor Registrado", info)

# Ventana principal
ventana = tk.Tk()
ventana.title("Registro de Doctores")
ventana.geometry("420x420")
ventana.configure(bg="lightblue")

# Etiquetas y entradas
tk.Label(ventana, text="Nombre:", bg="lightblue").pack()
entryNombre = tk.Entry(ventana)
entryNombre.pack()

tk.Label(ventana, text="Dirección:", bg="lightblue").pack()
entryDireccion = tk.Entry(ventana)
entryDireccion.pack()

tk.Label(ventana, text="Teléfono:", bg="lightblue").pack()
entryTelefono = tk.Entry(ventana)
entryTelefono.pack()

# Radiobutton de especialidad
tk.Label(ventana, text="Especialidad:", bg="lightblue").pack()
especialidad_var = tk.StringVar(value="General")

tk.Radiobutton(ventana, text="General", variable=especialidad_var, value="General", bg="lightblue").pack()
tk.Radiobutton(ventana, text="Cardiología", variable=especialidad_var, value="Cardiología", bg="lightblue").pack()
tk.Radiobutton(ventana, text="Pediatría", variable=especialidad_var, value="Pediatría", bg="lightblue").pack()
tk.Radiobutton(ventana, text="Neurología", variable=especialidad_var, value="Neurología", bg="lightblue").pack()

# Radiobutton de disponibilidad
tk.Label(ventana, text="Disponibilidad:", bg="lightblue").pack()
disponibilidad_var = tk.StringVar(value="Mañana")

tk.Radiobutton(ventana, text="Mañana", variable=disponibilidad_var, value="Mañana", bg="lightblue").pack()
tk.Radiobutton(ventana, text="Tarde", variable=disponibilidad_var, value="Tarde", bg="lightblue").pack()
tk.Radiobutton(ventana, text="Noche", variable=disponibilidad_var, value="Noche", bg="lightblue").pack()

# Botón registrar
tk.Button(ventana, text="Registrar", command=registrar_doctor, bg="green", fg="white").pack(pady=10)

ventana.mainloop()
