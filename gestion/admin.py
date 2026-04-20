from django.contrib import admin
from .models import Cliente, Categoria, Producto

# --- RETO 3: Definición de la Acción Personalizada ---
@admin.action(description="Incrementar stock en 20 unidades")
def aumentar_stock_20(modeladmin, request, queryset):
    # El queryset contiene los productos que seleccionaste en los cuadritos
    for producto in queryset:
        producto.stock += 20
        producto.save()
    
    # Mensaje de éxito que aparecerá arriba en el admin
    modeladmin.message_user(request, f"¡Éxito! Se incrementó el stock de {queryset.count()} productos.")

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    # Campos que se mostrarán en la lista principal del admin
    list_display = ('dni', 'nombres', 'apellidos', 'email', 'telefono', 'fecha_registro')
    # Agregar una barra de búsqueda para encontrar clientes por DNI o Apellido
    search_fields = ('dni', 'apellidos', 'email')
    # Agregar un filtro lateral por fecha de registro
    list_filter = ('fecha_registro',)
    # Ordenar por apellidos por defecto
    ordering = ('apellidos',)

# Reto 2: Registro de Categoría
admin.site.register(Categoria)

# Reto 2 y 3: Registro de Producto
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'fecha_registro') # Campos principales
    list_filter = ('categoria',) # Filtro por categoría
    search_fields = ('nombre',)
    actions = [aumentar_stock_20]