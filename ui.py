from colorama import Fore, Style


def mostrar_exito(texto):
    print(Fore.GREEN + f"✔ {texto}")


def mostrar_error(texto):
    print(Fore.RED + f"✘ {texto}")


def mostrar_aviso(texto):
    print(Fore.YELLOW + f"! {texto}")


def mostrar_titulo(texto):
    print()
    print(Fore.CYAN + Style.BRIGHT + f"=== {texto} ===")


def mostrar_tabla(productos):
    if not productos:
        mostrar_aviso("No hay productos para mostrar.")
        return

    encabezado = f"{'ID':<5}{'NOMBRE':<22}{'CANT.':<8}{'PRECIO':<12}{'CATEGORÍA':<16}DESCRIPCIÓN"
    print(Fore.CYAN + Style.BRIGHT + encabezado)
    print(Fore.CYAN + "-" * 85)

    for producto in productos:
        id_, nombre, descripcion, cantidad, precio, categoria = producto
        print(
            f"{id_:<5}{nombre[:20]:<22}{cantidad:<8}"
            f"${precio:<11.2f}{(categoria or '')[:14]:<16}{descripcion or ''}"
        )

    print(Fore.CYAN + "-" * 85)
    print(f"Total: {len(productos)} producto(s)")