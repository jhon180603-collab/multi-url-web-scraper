# parser.py
from bs4 import BeautifulSoup

def extraer_productos(html: str) -> list[dict]:
    """
    Parsea el HTML recibido y extrae una lista de productos.
    Cada producto es un diccionario con nombre y precio.
    """

    # Si el HTML está vacío, no se puede parsear
    if not html:
        return []

    # Construcción del árbol DOM
    soup = BeautifulSoup(html, "html.parser")

    productos = []

    # Buscar contenedores de productos
    items = soup.find_all("article", class_="product_pod")

    for item in items:
        # Extraer el nombre y el precio si están presentes
        nombre_tag = item.find("h3").find("a")
        nombre = nombre_tag["title"].strip() if nombre_tag else ""
         # Precio
        precio_tag = item.find("p", class_="price_color")
        precio = precio_tag.text.strip() if precio_tag else ""


        productos.append({
            "nombre": nombre_tag.get_text(strip=True) if nombre_tag else "",
            "precio": precio_tag.get_text(strip=True) if precio_tag else ""
        })

    return productos