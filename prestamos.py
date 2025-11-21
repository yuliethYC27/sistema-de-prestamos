from archivo import cargar_datos, guardar_datos

def agregar_prestamo():
    data = cargar_datos()
    prestamos = data["prestamos"]

    print("\n--- AGREGAR PRÉSTAMO ---")
    nombre = input("Nombre de la persona: ")
    monto = float(input("Monto prestado: "))
    fecha = input("Fecha del préstamo (AAAA-MM-DD): ")
    estado = "Pendiente"
    nuevo = {
        "nombre": nombre,
        "monto": monto,
        "fecha": fecha,
        "estado": estado,
        "saldo": monto
    }

    prestamos.append(nuevo)
    guardar_datos(data)

    print("✔️ Préstamo agregado exitosamente.\n")

def listar_prestamos():
    data = cargar_datos()
    prestamos = data["prestamos"]

    print("\n--- LISTA DE PRÉSTAMOS ---")

    if not prestamos:
        print("No hay préstamos registrados.\n")
        return

    for i, p in enumerate(prestamos, start=1):
        # Si el préstamo NO tiene saldo, se lo creamos automáticamente
        if "saldo" not in p:
            p["saldo"] = p["monto"]

        print(
            f"{i}. {p['nombre']} - Monto: ${p['monto']} - "
            f"Saldo: ${p['saldo']} - Fecha: {p['fecha']} - Estado: {p['estado']}"
        )

    guardar_datos(data) 
    print()

def actualizar_estado():
    data = cargar_datos()
    prestamos = data["prestamos"]

    listar_prestamos()

    if not prestamos:
        return

    indice = int(input("Seleccione el número a actualizar: ")) - 1

    if 0 <= indice < len(prestamos):
        nuevo_estado = input("Nuevo estado (Pendiente / Pagado): ")
        prestamos[indice]["estado"] = nuevo_estado.capitalize()
        guardar_datos(data)
        print("✔️ Estado actualizado.\n")
    else:
        print("❌ Opción inválida.\n")

def abonar_prestamo():
    data = cargar_datos()
    prestamos = data["prestamos"]

    print("\n--- ABONAR A UN PRÉSTAMO ---")
    listar_prestamos()

    if not prestamos:
        return

    indice = int(input("Seleccione el número del préstamo a abonar: ")) - 1

    if 0 <= indice < len(prestamos):

        # Reparación automática si falta saldo
        if "saldo" not in prestamos[indice]:
            prestamos[indice]["saldo"] = prestamos[indice]["monto"]

        print(f"Saldo actual: ${prestamos[indice]['saldo']}")
        abono = float(input("Valor del abono: "))

        if abono <= 0:
            print("❌ El abono debe ser mayor que 0.\n")
            return

        if abono > prestamos[indice]["saldo"]:
            print("❌ No puede abonar más de lo que debe.\n")
            return

        prestamos[indice]["saldo"] -= abono

        if prestamos[indice]["saldo"] == 0:
            prestamos[indice]["estado"] = "Pagado"

        guardar_datos(data)
        print("✔️ Abono registrado correctamente.\n")

    else:
        print("❌ Opción inválida.\n")
def eliminar_prestamo():
    data = cargar_datos()
    prestamos = data["prestamos"]

    listar_prestamos()

    if not prestamos:
        return

    indice = int(input("Seleccione el número a eliminar: ")) - 1

    if 0 <= indice < len(prestamos):
        prestamos.pop(indice)
        guardar_datos(data)
        print("✔️ Préstamo eliminado.\n")
    else:
        print("❌ Opción inválida.\n")