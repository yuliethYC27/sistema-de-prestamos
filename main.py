from prestamos import agregar_prestamo, listar_prestamos, actualizar_estado, eliminar_prestamo, abonar_prestamo

def menu():
    while True:
        print("===== SISTEMA DE PRÉSTAMOS =====")
        print("1. Agregar préstamo")
        print("2. Listados préstamos")
        print("3. Actualizar estado")
        print("4. Abonar a préstamo")
        print("5. Eliminar préstamo")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_prestamo()
        elif opcion == "2":
            listar_prestamos()
        elif opcion == "3":
            actualizar_estado()
        elif opcion == "4":
            abonar_prestamo()
        elif opcion == "5":
            eliminar_prestamo()
        elif opcion == "6":
            print("Saliendo...")
            break
        else:
            print("❌ Opción inválida.\n")

if __name__ == "__main__":
    menu()