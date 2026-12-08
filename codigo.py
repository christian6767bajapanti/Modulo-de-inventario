def mostrar_catalogo_rapido(inventario: dict) -> None:
    """Muestra un resumen rápido de códigos y nombres para facilitar su identificación."""
    if not inventario:
        print("\n[Aviso] El inventario está vacío.")
        return

    print("\n--- Códigos disponibles en Rio Supermarket ---")
    for codigo, datos in inventario.items():
        print(f"  Código: [{codigo}] -> {datos['Nombre']} ({datos['Categoría']}) | Stock: {datos['Cantidad']}")
    print("---------------------------------------------")


# 1. Crear inventario (4 pts)
def crear_inventario() -> dict:
    """Crea y retorna el inventario inicial con al menos 3 productos."""
    return {
        101: {
            "Nombre": "Arroz Blanco 1kg",
            "Categoría": "Granos",
            "Precio": 1.50,
            "Cantidad": 24,
        },
        102: {
            "Nombre": "Aceite Vegetal 1L",
            "Categoría": "Aceites",
            "Precio": 3.20,
            "Cantidad": 12,
        },
        103: {
            "Nombre": "Leche Entera 900ml",
            "Categoría": "Lácteos",
            "Precio": 1.85,
            "Cantidad": 4,
        },
        104: {
            "Nombre": "Pan de Molde",
            "Categoría": "Panadería",
            "Precio": 2.10,
            "Cantidad": 9,
        },
    }


# 2. Agregar producto (4 pts)
def agregar_producto(inventario: dict) -> None:
    """Solicita datos de un nuevo producto, valida entradas y lo agrega al inventario."""
    mostrar_catalogo_rapido(inventario)

    try:
        codigo_texto = input("Ingrese el código entero del nuevo producto (ej. 105): ").strip()
        codigo = int(codigo_texto)

        if codigo in inventario:
            raise ValueError(f"El código {codigo} ya existe en el inventario. Elija otro código.")

        nombre = input("Ingrese el nombre del producto: ").strip()
        if not nombre:
            raise ValueError("El nombre del producto no puede estar vacío.")

        categoria = input("Ingrese la categoría del producto: ").strip()
        if not categoria:
            raise ValueError("La categoría del producto no puede estar vacía.")

        precio = float(input("Ingrese el precio unitario (mayor que 0): ").strip().replace(",", "."))
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")

        cantidad = int(input("Ingrese la cantidad en stock (0 o mayor): ").strip())
        if cantidad < 0:
            raise ValueError("La cantidad en stock no puede ser negativa.")

    except ValueError as error:
        print(f"\n[Error al agregar producto]: {error}")
        return

    inventario[codigo] = {
        "Nombre": nombre,
        "Categoría": categoria,
        "Precio": round(precio, 2),
        "Cantidad": cantidad,
    }
    print(f"\n[Éxito] Producto '{nombre}' agregado con el código [{codigo}].")


# 3. Buscar producto (4 pts)
def buscar_producto(inventario: dict) -> dict | None:
    """Busca un producto por código; lanza KeyError personalizado si no existe."""
    mostrar_catalogo_rapido(inventario)

    try:
        codigo = int(input("Ingrese el código del producto a buscar: ").strip())

        # Demostración de uso de keys() e in junto con indexación inventario[codigo]
        if codigo not in inventario.keys():
            raise KeyError(f"No se encontró ningún producto registrado con el código [{codigo}].")

        # Indexación directa por clave
        producto = inventario[codigo]
        print(f"\n=== Producto encontrado [Código: {codigo}] ===")
        print(f"  Nombre    : {producto['Nombre']}")
        print(f"  Categoría : {producto['Categoría']}")
        print(f"  Precio    : ${producto['Precio']:.2f}")
        print(f"  Cantidad  : {producto['Cantidad']} unidades")
        return producto

    except ValueError:
        print("\n[Error]: Debe ingresar un número entero válido para el código.")
        return None
    except KeyError as error:
        print(f"\n[No encontrado]: {error}")
        return None


# 4. Estadísticas del inventario (4 pts)
def estadisticas(inventario: dict) -> dict:
    """Calcula y muestra estadísticas clave del inventario."""
    total_productos = len(inventario)

    if total_productos == 0:
        print("\nNo hay productos para calcular estadísticas.")
        return {
            "total_productos_distintos": 0,
            "total_unidades_stock": 0,
            "precio_promedio": 0.0,
            "stock_mayor_a_5": [],
            "categorias_unicas": set(),
        }

    total_unidades = sum(datos["Cantidad"] for datos in inventario.values())
    precio_promedio = sum(datos["Precio"] for datos in inventario.values()) / total_productos

    # Lista de comprensión con productos cuyo stock sea mayor a 5
    productos_stock_mayor_5 = [
        {"Código": codigo, "Nombre": datos["Nombre"], "Cantidad": datos["Cantidad"]}
        for codigo, datos in inventario.items()
        if datos["Cantidad"] > 5
    ]

    # Conjunto (set) con todas las categorías sin repetir
    categorias_unicas = {datos["Categoría"] for datos in inventario.values()}

    print("\n=== Estadísticas del Inventario - Rio Supermarket ===")
    print(f"  Total de productos distintos : {total_productos}")
    print(f"  Total de unidades en stock  : {total_unidades}")
    print(f"  Precio promedio              : ${precio_promedio:.2f}")
    print(f"  Categorías únicas            : {sorted(categorias_unicas)}")
    print("  Productos con stock > 5      :")
    if productos_stock_mayor_5:
        for item in productos_stock_mayor_5:
            print(f"    - [{item['Código']}] {item['Nombre']}: {item['Cantidad']} uds.")
    else:
        print("    - Ninguno")

    return {
        "total_productos_distintos": total_productos,
        "total_unidades_stock": total_unidades,
        "precio_promedio": round(precio_promedio, 2),
        "stock_mayor_a_5": productos_stock_mayor_5,
        "categorias_unicas": categorias_unicas,
    }


# 5. Exportar inventario (4 pts)
def exportar_inventario(inventario: dict) -> dict:
    """Retorna un diccionario {codigo: (nombre, categoría, precio, cantidad)}."""
    exportado = {
        codigo: (
            datos["Nombre"],
            datos["Categoría"],
            datos["Precio"],
            datos["Cantidad"],
        )
        for codigo, datos in inventario.items()
    }

    print("\n=== Inventario Exportado (Tuplas) ===")
    for codigo, tupla in exportado.items():
        print(f"  [{codigo}]: {tupla}")

    return exportado


def menu_principal() -> None:
    """Ejecuta el menú interactivo de Rio Supermarket."""
    inventario = crear_inventario()

    while True:
        mostrar_catalogo_rapido(inventario)
        print("\n=== SISTEMA DE INVENTARIO - RIO SUPERMARKET ===")
        print("1. Agregar producto")
        print("2. Buscar producto por código")
        print("3. Ver estadísticas del inventario")
        print("4. Exportar inventario (formato tuplas)")
        print("5. Salir")

        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            agregar_producto(inventario)
        elif opcion == "2":
            buscar_producto(inventario)
        elif opcion == "3":
            estadisticas(inventario)
        elif opcion == "4":
            exportar_inventario(inventario)
        elif opcion == "5":
            print("\nSaliendo del sistema de Rio Supermarket. ¡Hasta pronto!")
            break
        else:
            print("\n[Opción inválida]: Por favor elija un número del 1 al 5.")


if __name__ == "__main__":
    menu_principal()