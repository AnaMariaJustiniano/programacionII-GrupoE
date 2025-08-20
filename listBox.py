import tkinter as tk
from tkinter import messagebox
ventana = tk.Tk()
ventana.title("Ejemplo ListBox")

sintomasLabel=tk.Label(ventana, text="Síntomas")
sintomasLabel.grid(row=0, column=0, padx=5, pady=5, sticky="we")
# Crear ListBox
lista = tk.Listbox(ventana, selectmode=tk.SINGLE)
lista.insert(1, "Cardiología")
lista.insert(2, "Neurología")
lista.insert(3, "Pediatría")
lista.insert(4, "Dermatología")
lista.grid(row=0, column=1,  pady=10, sticky="w")

# Botón para mostrar selección
def mostrar():
    seleccionado = lista.get(lista.curselection())
    if seleccionado:
        tk.messagebox.showinfo("Selección", f"Has elegido: {seleccionado}")
    else:
        tk.Message.showinfo("Selección",f"No ha seleccionado ninguna opción")

btn = tk.Button(ventana, text="Mostrar selección", command=mostrar)
btn.grid(row=1, column=0, padx=10, pady=10)

ventana.mainloop()
