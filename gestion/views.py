from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria


def lista_productos(request, categoria_id=None):
    """
    Vista única que resuelve los 3 retos:
    1. Reto 1: Navegación y filtrado por categorías.
    2. Reto 2: Soporte para visualización de imágenes.
    3. Reto 3: Identificación de productos destacados.
    """

    # --- DATOS PARA EL MENÚ LATERAL ---
    categorias = Categoria.objects.all().order_by('nombre')

    # --- PRODUCTOS BASE ---
    productos = Producto.objects.select_related('categoria').all().order_by('nombre')
    categoria_seleccionada = None

    # --- FILTRADO POR CATEGORÍA ---
    if categoria_id:
        categoria_seleccionada = get_object_or_404(Categoria, id=categoria_id)
        productos = productos.filter(categoria=categoria_seleccionada)

        destacados = productos.filter(es_destacado=True).order_by('precio')[:3]
    else:
        destacados = (
            Producto.objects
            .select_related('categoria')
            .filter(es_destacado=True)
            .order_by('precio')[:3]
        )

    # --- CONTEXTO PARA EL TEMPLATE ---
    context = {
        'categorias': categorias,
        'productos': productos,
        'categoria_seleccionada': categoria_seleccionada,
        'destacados': destacados,
    }

    return render(request, 'gestion/index.html', context)