import requests

def obtener_categorias_ebooks():
    # Configuración de la API de Google Books
    url = "https://www.googleapis.com/books/v1/volumes"
    parametros = {
        'q': 'ebooks',
        'filter': 'paid-ebooks',  # eBooks de pago
        'maxResults': 40,         # Máximo permitido por solicitud
        'printType': 'books'
    }
    
    categorias = set()
    
    try:
        # Realizar solicitud a la API
        respuesta = requests.get(url, params=parametros)
        respuesta.raise_for_status()  # Verificar errores HTTP
        
        datos = respuesta.json()
        
        # Procesar cada libro en los resultados
        for item in datos.get('items', []):
            info = item.get('volumeInfo', {})
            if 'categories' in info:
                for categoria in info['categories']:
                    categorias.add(categoria)
        
        return sorted(list(categorias))
    
    except requests.exceptions.RequestException as e:
        print(f"Error al conectar con la API: {e}")
        return []

# Ejecutar y mostrar resultados
if __name__ == "__main__":
    print("Obteniendo categorías de eBooks...")
    categorias = obtener_categorias_ebooks()
    
    print("\nCategorías encontradas:")
    for i, categoria in enumerate(categorias, 1):
        print(f"{i}. {categoria}")
    
    print(f"\nTotal de categorías encontradas: {len(categorias)}")