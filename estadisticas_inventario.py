def estadisticas(inventario: dict[int, dict]) -> dict:
    """Calcula y devuelve las estadísticas solicitadas del inventario."""
    total_productos = len(inventario)
    total_unidades = sum(producto["Cantidad"] for producto in inventario.values())
    precio_promedio = (
        sum(producto["Precio"] for producto in inventario.values()) / total_productos
        if total_productos > 0
        else 0.0
    )

    # Lista de comprensión con productos cuyo stock sea mayor a 5
    stock_mayor_a_5 = [
        {"Código": codigo, **producto}
        for codigo, producto in inventario.items()
        if producto["Cantidad"] > 5
    ]

    # Conjunto (set) con todas las categorías sin repetir
    categorias_unicas = {producto["Categoría"] for producto in inventario.values()}

    return {
        "total_productos": total_productos,
        "total_unidades": total_unidades,
        "precio_promedio": round(precio_promedio, 2),
        "stock_mayor_a_5": stock_mayor_a_5,
        "categorias_unicas": categorias_unicas,
    }