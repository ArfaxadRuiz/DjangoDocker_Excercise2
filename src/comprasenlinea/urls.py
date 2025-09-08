from django.urls import path
from . import views

app_name = "comprasenlinea"

urlpatterns = [
    path("productos/", views.lista_productos, name="lista_productos"),
    path("agregar/<int:producto_id>/", views.agregar_carrito, name="agregar_carrito"),
    path("carrito/", views.ver_carrito, name="ver_carrito"),
    path("procesar/", views.procesar_pedido, name="procesar_pedido"),
]