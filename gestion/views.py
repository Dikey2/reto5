from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def lista_productos(request, categoria_id=None):
    """
    Vista única que resuelve los 3 retos:
    1. Reto 1: Navegación y filtrado por categorías.
    2. Reto 2: Soporte para visualización de imágenes.
    3. Reto 3: Identificación de productos destacados (más baratos).
    """
    
    # --- DATOS PARA EL MENÚ LATERAL (Reto 1) ---
    # Obtenemos todas las categorías para que el menú siempre esté visible
    categorias = Categoria.objects.all()
    
    # --- LÓGICA DE FILTRADO (Reto 1 y 3) ---
    productos = Producto.objects.all()
    categoria_seleccionada = None

    # Si recibimos un ID de categoría, filtramos los productos
    if categoria_id:
        categoria_seleccionada = get_object_or_404(Categoria, id=categoria_id)
        productos = productos.filter(categoria=categoria_seleccionada)
        # Reto 3 mejorado: Destacados de la categoría seleccionada
        destacados = productos.filter(es_destacado=True)[:3]
    else:
        # Destacados generales para la página de inicio
        destacados = Producto.objects.filter(es_destacado=True)[:3]

    # --- LÓGICA DE PRODUCTOS DESTACADOS (Reto 3) ---
    # Ejemplo: Obtenemos los 3 productos con el precio más bajo del catálogo
    # Esto ayuda al usuario a encontrar ofertas rápidamente.

    # --- CONTEXTO PARA EL TEMPLATE ---
    context = {
        'categorias': categorias,
        'productos': productos,
        'categoria_seleccionada': categoria_seleccionada,
        'destacados': destacados,
    }

    # Renderizamos en la ruta de carpeta que configuraste
    return render(request, 'gestion/index.html', context)