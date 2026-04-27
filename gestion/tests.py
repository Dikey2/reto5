from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def lista_productos(request, categoria_nombre=None):
    # Traemos todas las categorías para el menú lateral
    categorias = Categoria.objects.all()
    
    # Por defecto, mostramos todos los productos
    productos = Producto.objects.all()
    categoria_seleccionada = None

    # Si la URL trae un nombre de categoría, filtramos
    if categoria_nombre:
        categoria_seleccionada = get_object_or_404(Categoria, nombre=categoria_nombre)
        productos = productos.filter(categoria=categoria_seleccionada)

    return render(request, 'tienda/index.html', {
        'productos': productos,
        'categorias': categorias,
        'categoria_seleccionada': categoria_seleccionada,
    })