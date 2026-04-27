from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_productos, name='index'), # Esto ahora es /tienda/
    path('categoria/<int:categoria_id>/', views.lista_productos, name='productos_por_categoria'), # /tienda/categoria/ID/
]