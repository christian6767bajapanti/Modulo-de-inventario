def crear_inventario() -> dict[int, dict]:
    """retornar al inventario inicial con al menos 3 productos"""
    inventario = {
        101: {
            "Nombre": "Arroz Blanco 1kg",
            "Categoria": "Granos",
            "Precio": 1.50,
            "Cantidad": 40,
        },
        102: {
            "Nombre": "Leche Entera 1L",
            "Categoria": "Lacteos",
            "Precio": 1.80,
            "Cantidad": 12,
        },
        103: {
            "Nombre": "Aceite Vegetal 900ml",
            "Categoria": "Aceites",
            "Precio": 3.25,
            "Cantidad": 4,
        },
    }
    return inventario

