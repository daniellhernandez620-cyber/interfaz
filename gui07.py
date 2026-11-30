import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Pestañas y selección")

notas = ttk.Notebook(ventana)  # Administrador de pestañas
notas.pack(fill="both", expand=True, padx=12, pady=12)

pagina1 = ttk.Frame(notas, padding=14)
pagina2 = ttk.Frame(notas, padding=14)

notas.add(pagina1, text="Registro")   # Agregar primera pestaña
notas.add(pagina2, text="Ayuda")      # Agregar segunda pestaña

programa = ttk.Combobox(pagina1, values=["ADSO", "Programación"], state="readonly")
programa.pack(pady=8)
programa.current(0)  # Seleccionar primera opción

ttk.Label(pagina2, text="Seleccione el programa del estudiante").pack()

ventana.mainloop()