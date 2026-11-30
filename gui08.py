import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Tabla de estudiantes")

columnas = ("nombre", "programa")  # Identificadores de columnas
tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=5)
tabla.heading("nombre", text="Nombre")  # Encabezado visible

tabla.heading("programa", text="Programa")
tabla.insert("", "end", values=("Ana", "ADSO"))  # Primera fila

tabla.insert("", "end", values=("Luis", "Programación"))  # Segunda fila
tabla.pack(fill="both", expand=True, padx=12, pady=12)

ventana.mainloop()