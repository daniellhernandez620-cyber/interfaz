import tkinter as tk  # Interfaz gráfica estándar
from tkinter import ttk, messagebox  # Controles temáticos y diálogos

class AplicacionEstudiantes:
    """Interfaz sencilla de registro local en memoria."""

    def __init__(self, raiz):
        self.raiz = raiz  # Conservar referencia a la ventana principal
        self.raiz.title("Gestión de estudiantes")
        self.raiz.geometry("690x440")

        # Variables enlazadas a los campos de captura.
        self.nombre = tk.StringVar()
        self.programa = tk.StringVar()

        # Marco del formulario: organiza los controles de entrada.
        formulario = ttk.LabelFrame(raiz, text="Datos del estudiante", padding=12)
        formulario.pack(fill="x", padx=15, pady=12)

        ttk.Label(formulario, text="Nombre:").grid(row=0, column=0, sticky="w")
        self.campo_nombre = ttk.Entry(formulario, textvariable=self.nombre, width=30)
        self.campo_nombre.grid(row=0, column=1, padx=8, pady=5)

        ttk.Label(formulario, text="Programa:").grid(row=1, column=0, sticky="w")
        self.lista_programa = ttk.Combobox(
            formulario, textvariable=self.programa,
            values=["ADSO", "Técnico en programación"], state="readonly"
        )
        self.lista_programa.grid(row=1, column=1, padx=8, pady=5, sticky="ew")

                # El parámetro command recibe la función, sin paréntesis.
        ttk.Button(formulario, text="Agregar", command=self.agregar).grid(
            row=0, column=2, padx=12
        )
        ttk.Button(formulario, text="Limpiar", command=self.limpiar).grid(
            row=1, column=2, padx=12
        )

        # Crear tabla con dos columnas y encabezados visibles.
        marco_tabla = ttk.Frame(raiz, padding=(15, 2, 15, 2))
        marco_tabla.pack(fill="both", expand=True)
        self.tabla = ttk.Treeview(
            marco_tabla, columns=("nombre", "programa"),
            show="headings", selectmode="extended"
        )
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("programa", text="Programa")
        self.tabla.column("nombre", width=260)
        self.tabla.column("programa", width=260)

        # Vincular desplazamiento a la tabla.
        desplazamiento = ttk.Scrollbar(
            marco_tabla, orient="vertical", command=self.tabla.yview
        )
        self.tabla.configure(yscrollcommand=desplazamiento.set)
        desplazamiento.pack(side="right", fill="y")
        self.tabla.pack(side="right", fill="both", expand=True)
        
        ttk.Button(raiz, text="Eliminar seleccionados",
                   command=self.eliminar).pack(pady=12)
        self.campo_nombre.focus_set()  # Preparar la escritura.

    def agregar(self):
        # Limpiar espacios y validar los datos introducidos.
        nombre = self.nombre.get().strip()
        programa = self.programa.get().strip()
        if not nombre or not programa:
            messagebox.showwarning("Faltan datos", "Complete nombre y programa")
            return
        # Insertar los datos como una nueva fila en el Treeview.
        self.tabla.insert("", "end", values=(nombre, programa))
        self.limpiar()  # Preparar formulario para otro registro.

    def limpiar(self):
        self.nombre.set("")  # Vaciar variable de nombre.
        self.programa.set("")  # Vaciar selección de programa.
        self.campo_nombre.focus_set()

    def eliminar(self):
        seleccion = self.tabla.selection()  # Obtener IDs seleccionados.
        if not seleccion:
            messagebox.showinfo("Selección", "Seleccione al menos una fila")
            return
        if messagebox.askyesno("Confirmación", "¿Eliminar las filas seleccionadas?"):
            for fila in seleccion:
                self.tabla.delete(fila)  # Eliminar por identificador.


if __name__ == "__main__":
    ventana = tk.Tk()  # Crear una sola raíz.
    app = AplicacionEstudiantes(ventana)  # Construir interfaz.
    ventana.mainloop()  # Procesar eventos.
