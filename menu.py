from colorama import Fore, Style
from config import registrar_log
from productos import (
    actualizar_producto,
    eliminar_producto,
    registrar_producto,
    ver_productos,
)
from ui import mostrar_error


def mostrar_menu():
    print()
    print(Fore.MAGENTA + Style.BRIGHT + "╔══════════════════════════════════╗")
    print(Fore.MAGENTA + Style.BRIGHT + "║       SISTEMA DE INVENTARIO      ║")
    print(Fore.MAGENTA + Style.BRIGHT + "╚══════════════════════════════════╝")
    print("1. Registrar producto")
    print("2. Ver productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("0. Salir")


def ejecutar_menu():
    acciones = {
        "1": registrar_producto,
        "2": ver_productos,
        "3": actualizar_producto,
        "4": eliminar_producto,
    }

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()
        if opcion == "0":
            registrar_log("INFO", "Programa finalizado.")
            print(Fore.CYAN + "¡Hasta luego!")
            break
        elif opcion in acciones:
            acciones[opcion]()
        else:
            mostrar_error("Opción inválida. Probá de nuevo.")