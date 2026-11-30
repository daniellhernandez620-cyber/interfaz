import tkinter as tk
from tkinter import ttk, messagebox

ventana = tk.Tk()
ventana.title("Confirmar salida")

def confirmar_salida(): # Preguntar antes de cerrar
    if messagebox.askyesno("Salir", "¿Desea cerrar la aplicación?"): # Pregunta al usuario
        ventana.destroy() # Cerrar solo si el usuario confirma

ttk.Button(ventana, text="Salir", command=confirmar_salida).pack(padx=30, pady=25) # Empaquetar el boton de salida
ventana.protocol("WM_DELETE_WINDOW", confirmar_salida) # Clic en x
ventana.mainloop()