# cleaner.py

def limpiar_productos(productos: list[dict]) -> list[dict]:
    """
    Recibe una lista de diccionarios con datos crudos
    y retorna una versión normalizada.
    """

    productos_limpios = []

    for p in productos:
        # Normalización del nombre: se eliminan espacios y se capitaliza
        nombre = p.get("nombre", "").strip().title()

        # Limpieza del precio: elimina símbolos y espacios
        precio_raw = p.get("precio", "")
        precio = precio_raw.replace("$", "").strip()

        # Se construye el diccionario limpio
        productos_limpios.append({
            "nombre": nombre,
            "precio": precio,
        })

    return productos_limpios