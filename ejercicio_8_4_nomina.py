import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class Empleado:
    def __init__(
        self,
        nombre: str,
        apellidos: str,
        cargo: str,
        genero: str,
        salario_dia: float,
        dias_trabajados: int,
        otros_ingresos: float,
        pagos_salud: float,
        aporte_pensiones: float,
    ):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nomina(self) -> float:
        return (
            (self.dias_trabajados * self.salario_dia)
            + self.otros_ingresos
            - self.pagos_salud
            - self.aporte_pensiones
        )


class ListaEmpleados:
    def __init__(self):
        self.lista: list[Empleado] = []

    def agregar_empleado(self, empleado: Empleado) -> None:
        self.lista.append(empleado)

    def calcular_total_nomina(self) -> float:
        return sum(emp.calcular_nomina() for emp in self.lista)

    def convertir_texto(self) -> str:
        lineas = []
        for emp in self.lista:
            lineas.append(
                f"Nombre = {emp.nombre}\n"
                f"Apellidos = {emp.apellidos}\n"
                f"Cargo = {emp.cargo}\n"
                f"Género = {emp.genero}\n"
                f"Salario = ${emp.salario_dia:,.2f}\n"
                f"Días trabajados = {emp.dias_trabajados}\n"
                f"Otros ingresos = ${emp.otros_ingresos:,.2f}\n"
                f"Pagos salud = ${emp.pagos_salud:,.2f}\n"
                f"Aportes pensiones = ${emp.aporte_pensiones:,.2f}\n"
                f"Salario mensual = ${emp.calcular_nomina():,.2f}\n"
                f"----------------------------------------"
            )
        lineas.append(f"Total nómina = ${self.calcular_total_nomina():,.2f}")
        return "\n".join(lineas)


class VentanaAgregarEmpleado(tk.Toplevel):
    def __init__(self, parent: tk.Tk, lista_empleados: ListaEmpleados):
        super().__init__(parent)
        self.lista_empleados = lista_empleados
        self.title("Agregar Empleado")
        self.geometry("390x480")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        frame = tk.Frame(self, padx=15, pady=12)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky="w", pady=4)
        self.entry_nombre = tk.Entry(frame, width=25)
        self.entry_nombre.grid(row=0, column=1, pady=4)

        tk.Label(frame, text="Apellidos:").grid(row=1, column=0, sticky="w", pady=4)
        self.entry_apellidos = tk.Entry(frame, width=25)
        self.entry_apellidos.grid(row=1, column=1, pady=4)

        tk.Label(frame, text="Cargo:").grid(row=2, column=0, sticky="nw", pady=4)
        self.listbox_cargo = tk.Listbox(frame, height=3, width=25, exportselection=False)
        for cargo in ("Directivo", "Estratégico", "Operativo"):
            self.listbox_cargo.insert(tk.END, cargo)
        self.listbox_cargo.selection_set(0)
        self.listbox_cargo.grid(row=2, column=1, pady=4)

        tk.Label(frame, text="Género:").grid(row=3, column=0, sticky="w", pady=4)
        frame_genero = tk.Frame(frame)
        frame_genero.grid(row=3, column=1, sticky="w", pady=4)
        self.var_masculino = tk.BooleanVar(value=True)
        self.var_femenino = tk.BooleanVar(value=False)

        self.chk_masculino = tk.Checkbutton(
            frame_genero,
            text="Masculino",
            variable=self.var_masculino,
            command=self.seleccionar_masculino,
        )
        self.chk_masculino.pack(side="left")

        self.chk_femenino = tk.Checkbutton(
            frame_genero,
            text="Femenino",
            variable=self.var_femenino,
            command=self.seleccionar_femenino,
        )
        self.chk_femenino.pack(side="left")

        tk.Label(frame, text="Salario por día:").grid(row=4, column=0, sticky="w", pady=4)
        self.entry_salario = tk.Entry(frame, width=25)
        self.entry_salario.grid(row=4, column=1, pady=4)

        tk.Label(frame, text="Días trabajados:").grid(row=5, column=0, sticky="w", pady=4)
        self.spin_dias = tk.Spinbox(frame, from_=1, to=31, width=23)
        self.spin_dias.delete(0, tk.END)
        self.spin_dias.insert(0, "30")
        self.spin_dias.grid(row=5, column=1, pady=4)

        tk.Label(frame, text="Otros ingresos:").grid(row=6, column=0, sticky="w", pady=4)
        self.entry_otros = tk.Entry(frame, width=25)
        self.entry_otros.grid(row=6, column=1, pady=4)

        tk.Label(frame, text="Pagos por salud:").grid(row=7, column=0, sticky="w", pady=4)
        self.entry_salud = tk.Entry(frame, width=25)
        self.entry_salud.grid(row=7, column=1, pady=4)

        tk.Label(frame, text="Aporte pensiones:").grid(row=8, column=0, sticky="w", pady=4)
        self.entry_pensiones = tk.Entry(frame, width=25)
        self.entry_pensiones.grid(row=8, column=1, pady=4)

        frame_botones = tk.Frame(frame)
        frame_botones.grid(row=9, column=0, columnspan=2, pady=15)

        btn_agregar = tk.Button(
            frame_botones,
            text="Agregar",
            command=self.agregar_empleado,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
        )
        btn_agregar.grid(row=0, column=0, padx=6)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar_campos,
            width=12,
        )
        btn_limpiar.grid(row=0, column=1, padx=6)

    def seleccionar_masculino(self):
        if self.var_masculino.get():
            self.var_femenino.set(False)
        else:
            self.var_masculino.set(True)

    def seleccionar_femenino(self):
        if self.var_femenino.get():
            self.var_masculino.set(False)
        else:
            self.var_femenino.set(True)

    def agregar_empleado(self):
        nombre = self.entry_nombre.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        seleccion_cargo = self.listbox_cargo.curselection()

        if not nombre or not apellidos or not seleccion_cargo:
            messagebox.showwarning("Campos incompletos", "Complete todos los campos obligatorios.", parent=self)
            return

        cargo = self.listbox_cargo.get(seleccion_cargo[0])
        genero = "Masculino" if self.var_masculino.get() else "Femenino"

        try:
            salario_dia = float(self.entry_salario.get().strip())
            dias = int(self.spin_dias.get().strip())
            otros = float(self.entry_otros.get().strip())
            salud = float(self.entry_salud.get().strip())
            pensiones = float(self.entry_pensiones.get().strip())

            if dias < 1 or dias > 31:
                raise ValueError("Los días trabajados deben estar entre 1 y 31.")
            if salario_dia < 0 or otros < 0 or salud < 0 or pensiones < 0:
                raise ValueError("Los valores monetarios no pueden ser negativos.")

            empleado = Empleado(
                nombre, apellidos, cargo, genero, salario_dia, dias, otros, salud, pensiones
            )
            self.lista_empleados.agregar_empleado(empleado)
            messagebox.showinfo("Empleado agregado", "El empleado ha sido agregado exitosamente.", parent=self)
            self.limpiar_campos()
        except ValueError as e:
            msg = str(e)
            if "could not convert" in msg or "invalid literal" in msg:
                msg = "Verifique que los campos numéricos tengan valores válidos."
            messagebox.showerror("Error de validación", msg, parent=self)

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)
        self.listbox_cargo.selection_clear(0, tk.END)
        self.listbox_cargo.selection_set(0)
        self.var_masculino.set(True)
        self.var_femenino.set(False)
        self.entry_salario.delete(0, tk.END)
        self.spin_dias.delete(0, tk.END)
        self.spin_dias.insert(0, "30")
        self.entry_otros.delete(0, tk.END)
        self.entry_salud.delete(0, tk.END)
        self.entry_pensiones.delete(0, tk.END)


class VentanaNomina(tk.Toplevel):
    def __init__(self, parent: tk.Tk, lista_empleados: ListaEmpleados):
        super().__init__(parent)
        self.title("Nómina de Empleados")
        self.geometry("460x340")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        tk.Label(
            self, text="Detalle de Nómina Mensual", font=("Arial", 12, "bold")
        ).pack(pady=10)

        frame_tabla = tk.Frame(self, padx=15)
        frame_tabla.pack(fill="both", expand=True)

        columnas = ("nombre", "apellidos", "sueldo")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=9)
        tabla.heading("nombre", text="Nombre")
        tabla.heading("apellidos", text="Apellidos")
        tabla.heading("sueldo", text="Sueldo Mensual")

        tabla.column("nombre", width=130)
        tabla.column("apellidos", width=140)
        tabla.column("sueldo", width=140, anchor="e")

        for emp in lista_empleados.lista:
            tabla.insert(
                "",
                tk.END,
                values=(emp.nombre, emp.apellidos, f"${emp.calcular_nomina():,.2f}"),
            )

        tabla.pack(fill="both", expand=True)

        total = lista_empleados.calcular_total_nomina()
        tk.Label(
            self,
            text=f"Total nómina mensual = ${total:,.2f}",
            font=("Arial", 11, "bold"),
            fg="#1B5E20",
        ).pack(pady=12)


class VentanaPrincipal:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Nómina - Ejercicio 8.4 (Pág. 517)")
        self.root.geometry("420x260")
        self.root.resizable(False, False)
        self.empleados = ListaEmpleados()

        barra_menu = tk.Menu(self.root)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(label="Agregar empleado", command=self.abrir_agregar_empleado)
        menu_opciones.add_command(label="Calcular nómina", command=self.abrir_calcular_nomina)
        menu_opciones.add_separator()
        menu_opciones.add_command(label="Guardar archivo", command=self.guardar_archivo)

        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.root.config(menu=barra_menu)

        tk.Label(
            root,
            text="Sistema de Gestión de Nómina",
            font=("Arial", 15, "bold"),
        ).pack(pady=45)

        tk.Label(
            root,
            text="Utilice la barra de menú superior para agregar empleados,\ncalcular la nómina o guardar el archivo Nómina.txt.",
            font=("Arial", 10),
            fg="#444444",
        ).pack(pady=5)

    def abrir_agregar_empleado(self):
        VentanaAgregarEmpleado(self.root, self.empleados)

    def abrir_calcular_nomina(self):
        if not self.empleados.lista:
            messagebox.showinfo("Sin registros", "Aún no hay empleados registrados en la nómina.")
            return
        VentanaNomina(self.root, self.empleados)

    def guardar_archivo(self):
        if not self.empleados.lista:
            messagebox.showwarning("Nómina vacía", "Agregue al menos un empleado antes de guardar el archivo.")
            return

        carpeta = filedialog.askdirectory(title="Seleccione la carpeta para guardar Nómina.txt")
        if not carpeta:
            return

        ruta_archivo = os.path.join(carpeta, "Nómina.txt")
        try:
            with open(ruta_archivo, "w", encoding="utf-8") as archivo:
                archivo.write(self.empleados.convertir_texto())
            messagebox.showinfo(
                "Archivo guardado",
                f"El archivo se ha guardado correctamente en:\n{ruta_archivo}",
            )
        except IOError as e:
            messagebox.showerror("Error al guardar", f"No se pudo guardar el archivo: {e}")


def main():
    ventana = tk.Tk()
    app = VentanaPrincipal(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()