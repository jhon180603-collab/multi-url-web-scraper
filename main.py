# main.py
import argparse
from fetcher import obtener_html
from parser import extraer_productos
from cleaner import limpiar_productos
from writer import guardar_csv, guardar_excel

def leer_urls(ruta: str) -> list[str]:
    urls = []
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            for linea in f:
                url = linea.strip()
                if url:
                    urls.append(url)
    except FileNotFoundError:
        print("❌ Archivo de URLs no encontrado.")
    return urls

def procesar_url(url: str) -> list[dict]:
    print(f"\n🔎 Procesando: {url}")

    html = obtener_html(url)
    if not html:
        print("⚠ No se pudo obtener HTML")
        return []

    productos = extraer_productos(html)
    productos_limpios = limpiar_productos(productos)

    # 👉 Agregamos la URL de origen (valor profesional)
    for p in productos_limpios:
        p["source_url"] = url

    print(f"✔ Encontrados: {len(productos_limpios)}")
    return productos_limpios

def main():
    parser = argparse.ArgumentParser(description="Scraper multi-URL a CSV/Excel")
    parser.add_argument("--url", help="URL única a procesar")
    parser.add_argument("--input", help="Archivo .txt con URLs (una por línea)")
    parser.add_argument("--output", default="resultados", help="Nombre base de salida")

    args = parser.parse_args()

    # Validación: al menos uno debe existir
    if not args.url and not args.input:
        print("❌ Debes proporcionar --url o --input")
        return

    todas_las_urls = []

    if args.url:
        todas_las_urls.append(args.url)

    if args.input:
        urls_archivo = leer_urls(args.input)
        todas_las_urls.extend(urls_archivo)

    if not todas_las_urls:
        print("❌ No hay URLs para procesar")
        return

    todos_los_productos = []

    for url in todas_las_urls:
        productos = procesar_url(url)
        todos_los_productos.extend(productos)

    if not todos_los_productos:
        print("❌ No se obtuvieron productos")
        return

    guardar_csv(args.output + ".csv", todos_los_productos)
    guardar_excel(args.output + ".xlsx", todos_los_productos)

    print(f"\n✅ Total productos: {len(todos_los_productos)}")
    print(f"📁 Archivos generados: {args.output}.csv / {args.output}.xlsx")

if __name__ == "__main__":
    main()