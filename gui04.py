import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Eventos")

nombre = tk.StringVar(value="")  # Estado conectado al campo
resultado = tk.StringVar(value="Escribe un nombre")  # Texto visible

def mostrar(event=None):  # event es opcional para botón y teclado
    # Botón de nombre.
    valor = nombre.get().strip()  # Recuperar texto actualizado
    resultado.set(f"Bienvenido, {valor}" if valor else "Ingrese un nombre")

campo = ttk.Entry(ventana, textvariable=nombre)
campo.pack(padx=20, pady=10)
campo.bind("<Return>", mostrar)  # Al presionar 'Enter' se ejecuta mostrar()
ttk.Button(ventana, text="Mostrar", command=mostrar).pack()
ttk.Label(ventana, textvariable=resultado).pack(pady=10)
campo.focus_set()
ventana.mainloop()