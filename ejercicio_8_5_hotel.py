from datetime import datetime
import tkinter as tk
from tkinter import messagebox


class Huesped:
    def __init__(self, nombres: str, apellidos: str, documento_identidad: int):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_ingreso: datetime | None = None
        self.fecha_salida: datetime | None = None

    def set_fecha_ingreso(self, fecha: datetime) -> None:
        self.fecha_ingreso = fecha

    def set_fecha_salida(self, fecha: datetime) -> None:
        self.fecha_salida = fecha

    def obtener_dias_alojamiento(self) -> int:
        if self.fecha_ingreso is None or self.fecha_salida is None:
            return 0
        diferencia = self.fecha_salida - self.fecha_ingreso
        return diferencia.days


class Habitacion:
    def __init__(self, numero_habitacion: int, disponible: bool, precio_dia: float):
        self.numero_habitacion = numero_habitacion
        self.disponible = disponible
        self.precio_dia = precio_dia
        self.huesped: Huesped | None = None

    def set_huesped(self, huesped: Huesped | None) -> None:
        self.huesped = huesped


class Hotel:
    def __init__(self):
        self.lista_habitaciones: list[Habitacion] = []
        for i in range(1, 11):
            precio = 120000.0 if i <= 5 else 160000.0
            self.lista_habitaciones.append(Habitacion(i, True, precio))

    def buscar_habitacion(self, numero: int) -> Habitacion | None:
        for hab in self.lista_habitaciones:
            if hab.numero_habitacion == numero:
                return hab
        return None

    def buscar_fecha_ingreso_habitacion(self, numero: int) -> str:
        hab = self.buscar_habitacion(numero)
        if hab and hab.huesped and hab.huesped.fecha_ingreso:
            return hab.huesped.fecha_ingreso.strftime("%Y-%m-%d")
        return ""

    def buscar_habitacion_ocupada(self, numero: int) -> bool:
        hab = self.buscar_habitacion(numero)
        if hab is not None:
            return not hab.disponible
        return False


class VentanaIngreso(tk.Toplevel):
    def __init__(
        self,
        parent: tk.Toplevel,
        hotel: Hotel,
        numero_habitacion: int,
        callback_actualizar,
    ):
        super().__init__(parent)
        self.hotel = hotel
        self.numero_habitacion = numero_habitacion
        self.callback_actualizar = callback_actualizar
        self.habitacion = self.hotel.buscar_habitacion(numero_habitacion)

        self.title("Ingreso de Huésped")
        self.geometry("380x320")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        frame = tk.Frame(self, padx=18, pady=15)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"Habitación: {self.numero_habitacion}",
            font=("Arial", 11, "bold"),
            fg="#1565C0",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        tk.Label(frame, text="Fecha (AAAA-MM-DD):").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_fecha = tk.Entry(frame, width=22)
        self.entry_fecha.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.entry_fecha.grid(row=1, column=1, pady=5)

        tk.Label(
            frame, text="Huésped", font=("Arial", 10, "bold")
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 4))

        tk.Label(frame, text="Nombre:").grid(row=3, column=0, sticky="w", pady=5)
        self.entry_nombre = tk.Entry(frame, width=22)
        self.entry_nombre.grid(row=3, column=1, pady=5)

        tk.Label(frame, text="Apellidos:").grid(row=4, column=0, sticky="w", pady=5)
        self.entry_apellidos = tk.Entry(frame, width=22)
        self.entry_apellidos.grid(row=4, column=1, pady=5)

        tk.Label(frame, text="Doc. Identidad:").grid(row=5, column=0, sticky="w", pady=5)
        self.entry_documento = tk.Entry(frame, width=22)
        self.entry_documento.grid(row=5, column=1, pady=5)

        frame_botones = tk.Frame(frame)
        frame_botones.grid(row=6, column=0, columnspan=2, pady=16)

        btn_aceptar = tk.Button(
            frame_botones,
            text="Aceptar",
            command=self.registrar_ingreso,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
        )
        btn_aceptar.grid(row=0, column=0, padx=6)

        btn_cancelar = tk.Button(
            frame_botones,
            text="Cancelar",
            command=self.destroy,
            width=12,
        )
        btn_cancelar.grid(row=0, column=1, padx=6)

    def registrar_ingreso(self):
        fecha_txt = self.entry_fecha.get().strip()
        nombres = self.entry_nombre.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        doc_txt = self.entry_documento.get().strip()

        if not fecha_txt or not nombres or not apellidos or not doc_txt:
            messagebox.showerror(
                "Campos obligatorios",
                "Todos los campos son obligatorios.",
                parent=self,
            )
            return

        try:
            fecha_ingreso = datetime.strptime(fecha_txt, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Fecha inválida",
                "La fecha debe tener el formato AAAA-MM-DD.",
                parent=self,
            )
            return

        try:
            documento = int(doc_txt)
            if documento <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Documento inválido",
                "El número de documento de identidad debe ser numérico positivo.",
                parent=self,
            )
            return

        if self.habitacion is not None:
            huesped = Huesped(nombres, apellidos, documento)
            huesped.set_fecha_ingreso(fecha_ingreso)
            self.habitacion.set_huesped(huesped)
            self.habitacion.disponible = False

            messagebox.showinfo(
                "Registro exitoso",
                "El huésped ha sido registrado correctamente.",
                parent=self,
            )
            self.callback_actualizar()
            self.destroy()


class VentanaHabitaciones(tk.Toplevel):
    def __init__(self, parent: tk.Tk, hotel: Hotel):
        super().__init__(parent)
        self.hotel = hotel
        self.title("Habitaciones")
        self.geometry("660x360")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self.labels_estado: dict[int, tk.Label] = {}

        frame_grid = tk.Frame(self, padx=15, pady=15)
        frame_grid.pack(fill="both", expand=True)

        for idx, hab in enumerate(self.hotel.lista_habitaciones):
            fila = 0 if idx < 5 else 1
            columna = idx if idx < 5 else idx - 5

            celda = tk.Frame(
                frame_grid,
                relief="groove",
                borderwidth=2,
                padx=8,
                pady=10,
                width=115,
                height=105,
            )
            celda.grid(row=fila, column=columna, padx=5, pady=8)
            celda.grid_propagate(False)

            tk.Label(
                celda,
                text=f"Habitación {hab.numero_habitacion}",
                font=("Arial", 9, "bold"),
            ).pack()

            tk.Label(
                celda,
                text=f"${hab.precio_dia:,.0f}/día",
                font=("Arial", 8),
                fg="#555555",
            ).pack(pady=2)

            lbl_estado = tk.Label(celda, font=("Arial", 9, "bold"))
            lbl_estado.pack(pady=4)
            self.labels_estado[hab.numero_habitacion] = lbl_estado

        self.actualizar_estados()

        frame_seleccion = tk.Frame(self, pady=12)
        frame_seleccion.pack()

        tk.Label(
            frame_seleccion,
            text="Habitación a reservar:",
            font=("Arial", 10),
        ).grid(row=0, column=0, padx=6)

        self.spin_habitacion = tk.Spinbox(frame_seleccion, from_=1, to=10, width=8, font=("Arial", 10))
        self.spin_habitacion.grid(row=0, column=1, padx=6)

        btn_aceptar = tk.Button(
            frame_seleccion,
            text="Aceptar",
            command=self.seleccionar_habitacion,
            bg="#1565C0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
        )
        btn_aceptar.grid(row=0, column=2, padx=8)

    def actualizar_estados(self):
        for hab in self.hotel.lista_habitaciones:
            lbl = self.labels_estado[hab.numero_habitacion]
            if hab.disponible:
                lbl.config(text="Disponible", fg="#2E7D32")
            else:
                lbl.config(text="No disponible", fg="#C62828")

    def seleccionar_habitacion(self):
        try:
            numero = int(self.spin_habitacion.get().strip())
        except ValueError:
            messagebox.showerror("Dato inválido", "Ingrese un número de habitación válido.", parent=self)
            return

        habitacion = self.hotel.buscar_habitacion(numero)
        if habitacion is None:
            messagebox.showerror(
                "Error",
                "El número de habitación debe estar entre 1 y 10.",
                parent=self,
            )
            return

        if not habitacion.disponible:
            messagebox.showerror(
                "Habitación ocupada",
                "La habitación está ocupada.",
                parent=self,
            )
            return

        VentanaIngreso(self, self.hotel, numero, self.actualizar_estados)


class VentanaSalida(tk.Toplevel):
    def __init__(self, parent: tk.Tk, hotel: Hotel, numero_habitacion: int):
        super().__init__(parent)
        self.hotel = hotel
        self.numero_habitacion = numero_habitacion
        self.habitacion = self.hotel.buscar_habitacion(numero_habitacion)

        self.title("Salida Huéspedes")
        self.geometry("390x340")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        frame = tk.Frame(self, padx=18, pady=15)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"Habitación: {self.numero_habitacion}",
            font=("Arial", 11, "bold"),
            fg="#1565C0",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=4)

        fecha_ing_txt = self.hotel.buscar_fecha_ingreso_habitacion(self.numero_habitacion)
        tk.Label(
            frame,
            text=f"Fecha de ingreso: {fecha_ing_txt}",
            font=("Arial", 10),
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=4)

        tk.Label(
            frame,
            text="Fecha de salida (AAAA-MM-DD):",
            font=("Arial", 10),
        ).grid(row=2, column=0, sticky="w", pady=8)

        self.entry_fecha_salida = tk.Entry(frame, width=18)
        self.entry_fecha_salida.grid(row=2, column=1, pady=8)

        self.btn_calcular = tk.Button(
            frame,
            text="Calcular",
            command=self.calcular_total,
            bg="#1565C0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
        )
        self.btn_calcular.grid(row=3, column=0, columnspan=2, pady=8)

        self.lbl_dias = tk.Label(
            frame,
            text="Cantidad de días: -",
            font=("Arial", 10, "bold"),
        )
        self.lbl_dias.grid(row=4, column=0, columnspan=2, sticky="w", pady=5)

        self.lbl_total = tk.Label(
            frame,
            text="Total: $-",
            font=("Arial", 11, "bold"),
            fg="#1B5E20",
        )
        self.lbl_total.grid(row=5, column=0, columnspan=2, sticky="w", pady=5)

        self.btn_registrar_salida = tk.Button(
            frame,
            text="Registrar salida",
            command=self.registrar_salida,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            width=20,
            state="disabled",
        )
        self.btn_registrar_salida.grid(row=6, column=0, columnspan=2, pady=15)

    def calcular_total(self):
        if self.habitacion is None or self.habitacion.huesped is None:
            return

        fecha_txt = self.entry_fecha_salida.get().strip()
        if not fecha_txt:
            messagebox.showerror("Campo vacío", "Ingrese la fecha de salida.", parent=self)
            return

        try:
            fecha_salida = datetime.strptime(fecha_txt, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Fecha inválida",
                "La fecha de salida debe tener el formato AAAA-MM-DD.",
                parent=self,
            )
            return

        fecha_ingreso = self.habitacion.huesped.fecha_ingreso
        if fecha_ingreso is None or fecha_salida <= fecha_ingreso:
            messagebox.showerror(
                "Error en fecha",
                "La fecha de salida debe ser mayor a la fecha de ingreso.",
                parent=self,
            )
            self.btn_registrar_salida.config(state="disabled")
            return

        self.habitacion.huesped.set_fecha_salida(fecha_salida)
        dias = self.habitacion.huesped.obtener_dias_alojamiento()
        total = dias * self.habitacion.precio_dia

        self.lbl_dias.config(text=f"Cantidad de días: {dias}")
        self.lbl_total.config(text=f"Total: ${total:,.2f}")
        self.btn_registrar_salida.config(state="normal")

    def registrar_salida(self):
        if self.habitacion is not None:
            self.habitacion.set_huesped(None)
            self.habitacion.disponible = True
            messagebox.showinfo(
                "Salida registrada",
                "Se ha registrado la salida del huésped. La habitación queda disponible.",
                parent=self,
            )
            self.destroy()


class VentanaSeleccionSalida(tk.Toplevel):
    def __init__(self, parent: tk.Tk, hotel: Hotel):
        super().__init__(parent)
        self.hotel = hotel
        self.title("Salida de Huéspedes")
        self.geometry("340x160")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        frame = tk.Frame(self, padx=15, pady=18)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="Número de habitación a entregar (1-10):",
            font=("Arial", 10),
        ).pack(pady=5)

        self.entry_numero = tk.Entry(frame, width=15, font=("Arial", 10), justify="center")
        self.entry_numero.pack(pady=5)

        btn_aceptar = tk.Button(
            frame,
            text="Aceptar",
            command=self.verificar_habitacion,
            bg="#1565C0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=14,
        )
        btn_aceptar.pack(pady=10)

    def verificar_habitacion(self):
        dato = self.entry_numero.get().strip()
        try:
            numero = int(dato)
        except ValueError:
            messagebox.showerror(
                "Dato incorrecto",
                "Debe ingresar un número entero entre 1 y 10.",
                parent=self,
            )
            return

        if numero < 1 or numero > 10:
            messagebox.showerror(
                "Número incorrecto",
                "El número de habitación debe estar entre 1 y 10.",
                parent=self,
            )
            return

        if not self.hotel.buscar_habitacion_ocupada(numero):
            messagebox.showerror(
                "Habitación no ocupada",
                "La habitación seleccionada no está ocupada.",
                parent=self,
            )
            return

        master = self.master
        self.destroy()
        VentanaSalida(master, self.hotel, numero)


class VentanaPrincipal:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Hotel - Ejercicio 8.5 (Pág. 546)")
        self.root.geometry("420x250")
        self.root.resizable(False, False)
        self.hotel = Hotel()

        barra_menu = tk.Menu(self.root)
        menu_opciones = tk.Menu(barra_menu, tearoff=0)
        menu_opciones.add_command(
            label="Consultar habitaciones", command=self.abrir_consultar_habitaciones
        )
        menu_opciones.add_command(
            label="Salida de huéspedes", command=self.abrir_salida_huespedes
        )

        barra_menu.add_cascade(label="Menú", menu=menu_opciones)
        self.root.config(menu=barra_menu)

        tk.Label(
            root,
            text="Sistema de Gestión de Hotel",
            font=("Arial", 15, "bold"),
        ).pack(pady=45)

        tk.Label(
            root,
            text="Seleccione una opción en el menú superior para consultar\nhabitaciones o registrar la salida de un huésped.",
            font=("Arial", 10),
            fg="#444444",
        ).pack(pady=5)

    def abrir_consultar_habitaciones(self):
        VentanaHabitaciones(self.root, self.hotel)

    def abrir_salida_huespedes(self):
        VentanaSeleccionSalida(self.root, self.hotel)


def main():
    ventana = tk.Tk()
    app = VentanaPrincipal(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()