def agregar_producto(inventario: dict[int, dict]) -> None:
    """Valida los datos ingresados por el usuario e inserta un nuevo producto."""
    try:
        codigo = int(input("Ingrese el código del producto: ").strip())
        if codigo in inventario:
            raise ValueError(f"El código {codigo} ya existe en el inventario.")

        nombre = input("Ingrese el nombre del producto: ").strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        categoria = input("Ingrese la categoría del producto: ").strip()
        if not categoria:
            raise ValueError("La categoría no puede estar vacía.")

        precio = float(input("Ingrese el precio del producto: ").strip())
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")

        cantidad = int(input("Ingrese la cantidad en stock: ").strip())
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        inventario[codigo] = {
            "Nombre": nombre,
            "Categoría": categoria,
            "Precio": precio,
            "Cantidad": cantidad,
        }
        print(f"Producto '{nombre}' agregado correctamente.")

    except ValueError as e:
        print(f"Error de validación: {e}")