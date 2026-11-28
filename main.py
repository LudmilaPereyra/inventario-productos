from colorama import init
from db import crear_tabla
from menu import ejecutar_menu


def main():
    init(autoreset=True)  # Reinicia los colores automáticamente después de cada print
    crear_tabla()
    ejecutar_menu()


if __name__ == "__main__":
    main()