# fetcher.py

# Importa la librería requests, que permite hacer peticiones HTTP
import requests


def obtener_html(url: str) -> str:
    """
    Realiza una petición HTTP GET a la URL proporcionada
    y devuelve el contenido HTML como texto.

    Retorna:
        - HTML (str) si la petición es exitosa
        - "" (string vacío) si ocurre algún error
    """

    # Validación básica: verifica que la URL sea un string
    # y que comience con un esquema válido HTTP o HTTPS
    if not isinstance(url, str) or not url.startswith(("http://", "https://")):
        return ""  # Retorna vacío si la URL no es válida

    try:
        # Realiza la petición HTTP GET
        # timeout=10 evita que el programa se bloquee indefinidamente
        response = requests.get(url, timeout=10)

        # Lanza una excepción automáticamente si el status HTTP no es 200
        # (ej: 404, 500, 403, etc.)
        response.raise_for_status()
        # Establece la codificación a UTF-8 para manejar caracteres especiales correctamente
        response.encoding = "utf-8"

        # Devuelve el contenido de la respuesta como texto (HTML)
        return response.text

    except requests.Timeout:
        # Se ejecuta si la petición tarda más de 10 segundos
        print("Timeout: la petición tardó demasiado")

    except requests.ConnectionError:
        # Se ejecuta si hay problemas de red (sin internet, DNS, etc.)
        print("Error de conexión")

    except requests.HTTPError as e:
        # Se ejecuta si el servidor responde con error HTTP
        # e contiene información detallada del error
        print(f"Error HTTP: {e}")

    except requests.RequestException as e:
        # Captura cualquier otro error relacionado con requests
        print(f"Error general en la petición: {e}")

    # Si ocurre cualquier excepción, se retorna string vacío
    return ""