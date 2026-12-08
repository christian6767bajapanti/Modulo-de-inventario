def buscar_producto(inventario: dict[int, dict]) -> dict:
    """Busca un producto por su código usando keys(), in e indexación."""
    try:
        codigo = int(input("Ingrese el código del producto a buscar: ").strip())
    except ValueError:
        raise ValueError("El código ingresado debe ser un número entero.")

    if codigo not in inventario.keys():
        raise KeyError(f"El producto con código {codigo} no existe en el inventario.")

    return inventario[codigo]