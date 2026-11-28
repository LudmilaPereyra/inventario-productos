# Sistema de Inventario

Aplicación de consola en Python para gestionar un inventario de productos utilizando una base de datos SQLite y registro de eventos (logs).

## Funcionalidades

- **Registrar producto:** Alta de productos con nombre, descripción (opcional), cantidad, precio y categoría (opcional).
- **Ver productos:** Listado completo en formato tabla ordenado por ID.
- **Actualizar producto:** Modificación de los datos de un producto existente por su ID (permite mantener valores actuales presionando Enter).
- **Eliminar producto:** Baja de un producto por su ID con confirmación previa.
- **Validaciones:** Control de campos obligatorios, números enteros/decimales válidos y no negativos.
- **Logs:** Registro automático de operaciones y errores en `logs/inventario.log`.

## Estructura del proyecto

```text
.
├── config.py          # Configuración de rutas y registro de logs
├── db.py              # Conexión a SQLite y creación de tabla
├── main.py            # Punto de entrada del programa
├── menu.py            # Menú interactivo de opciones
├── productos.py       # Lógica CRUD de productos
├── ui.py              # Mensajes con color y tabla en consola
├── validaciones.py    # Validación de entradas del usuario
└── requirements.txt   # Dependencias externas del proyecto
```

## Requisitos

- Python 3.8 o superior
- `colorama`

## Instalación y ejecución

1. (Opcional) Crear y activar un entorno virtual:

   **En macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **En Windows:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Ejecutar el programa:
   ```bash
   python main.py
   ```
   *(En macOS/Linux, si no tenés el alias `python`, usar `python3 main.py`.)*

> **Nota:** Al iniciar por primera vez, el programa crea automáticamente la base de datos SQLite (`inventario.db`) y la carpeta `logs/`.
