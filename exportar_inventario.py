def exportar_inventario(inventario: dict[int, dict]) -> dict[int, tuple]:
    """Devuelve un diccionario con códigos como claves y tuplas con los datos como valores."""
    return {
        codigo: (
            datos["Nombre"],
            datos["Categoría"],
            datos["Precio"],
            datos["Cantidad"],
        )
        for codigo, datos in inventario.items()
    }