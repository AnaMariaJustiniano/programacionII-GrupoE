import tkinter as tk 
from tkinter import messagebox  
ventana=tk.Tk() 
ventana.title("Registro Doctores") 
ventana.geometry("600x400") 
ventana.configure(bg="#c58e8e") 
#nombre 
nombreLabel=tk.Label(ventana,text="Ingrese nombre") 
nombreLabel.grid(row=0,column=0,padx=10,pady=5) 
nombreLabel.configure(bg="#c58e8e") 
entryNombre=tk.Entry(ventana) 
entryNombre.grid(row=0,column=1) 
entryNombre.configure(bg="#c9a3a3") 
 
direccionLabel=tk.Label(ventana,text="Ingrese direccion") 
direccionLabel.grid(row=1,column=0,padx=10,pady=5,sticky="n") 
direccionLabel.configure(bg="#c58e8e") 
entryDireccion=tk.Entry(ventana) 
entryDireccion.grid(row=1,column=1,sticky="ns") 
entryDireccion.configure(bg="#c9a3a3") 
 
telefonoLabel=tk.Label(ventana,text="Ingrese  telefono") 
telefonoLabel.grid(row=2,column=0,padx=10,pady=5,sticky="n") 
telefonoLabel.configure(bg="#c58e8e") 
entryTelefono=tk.Entry(ventana) 
entryTelefono.grid(row=2,column=1,sticky="ns",padx=10,pady=5) 
entryTelefono.configure(bg="#c9a3a3") 
 
especialidadLabel=tk.Label(ventana,text="seleccione especialidad:") 
especialidadLabel.grid(row=3,column=0,padx=10,pady=5,sticky="n") 
especialidadLabel.configure(bg="#c58e8e") 
 
especialidad=tk.StringVar(value="Pediatria")    #es una variable espcial de tkinter que se utiliza para enlazar widgets ,que aprece eso por defecto 
rbPed=tk.Radiobutton(ventana,text="Pediatria",variable=especialidad,value
 ="Pediatria") 
rbPed.grid(row=4,column=1,padx=10,pady=5,sticky="w") 
rbcard=tk.Radiobutton(ventana,text="Cardiología",variable=especialidad,value="Cardiología") 
rbcard.grid(row=5,column=1,padx=10,pady=5,sticky="w") 
rbneuro=tk.Radiobutton(ventana,text="neurología",variable=especialidad,value="neurología") 
rbneuro.grid(row=6,column=1,padx=10,pady=5,sticky="w") 
rbPed.configure(bg="#cf9eb2") 
rbcard.configure(bg="#cf9eb2") 
rbcard.configure(bg="#cf9eb2") 
rbneuro.configure(bg="#cf9eb2") 
 
dispLabel=tk.Label(ventana,text="Disponibilidad:") 
dispLabel.grid(row=7,column=0,padx=10,pady=5,sticky="w") 
mañana=tk.BooleanVar() 
tarde=tk.BooleanVar() 
noche=tk.BooleanVar() 
cbmañana=tk.Checkbutton(ventana,text="mañana",variable=mañana) 
cbmañana.grid(row=8,column=1,sticky="w") 
cbtarde=tk.Checkbutton(ventana,text="tarde",variable=tarde) 
cbtarde.grid(row=9,column=1,sticky="w") 
cbnoche=tk.Checkbutton(ventana,text="noche",variable=noche) 
cbnoche.grid(row=10,column=1,sticky="w") 
cbmañana.configure(bg="#cf9eb2") 
cbtarde.configure(bg="#cf9eb2") 
cbnoche.configure(bg="#cf9eb2") 
dispLabel.configure(bg="#cf9eb2")   
    
 
def registrarDatos(): 
    datos=[]#es un vector 
    if mañana.get(): 
        datos.append("mañana") 
    if tarde.get(): 
        datos.append("tarde") 
    if noche.get(): 
        datos.append("noche") 
    if len(datos)>0: 
        datosTexto=','.join(datos) 
    else: 
        datosTexto='ninguna' 
        #cadena para mostrar todos los datos del formulario 
    info=( 
            f"Nombre:{entryNombre.get()}\n" 
            f"Direccion:{entryDireccion.get()}\n" 
            f"Telefono:{entryTelefono.get()}\n" 
            f"Sexo:{especialidad.get()}\n" 
            f"Enfermedades:{datosTexto}"         
        ) 
    messagebox.showinfo("Datos Registrados",info) 
    ventana.destroy()#cierra ventana  
btnRegistrar=tk.Button(ventana,text="DatosRegistrados",command=registrarDatos) 
btnRegistrar.grid(row=11,column=0,columnspan=2,pady=15)   
btnRegistrar.configure(bg="#e0c4cf") 
 
ventana.mainloop()