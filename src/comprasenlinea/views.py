from django.shortcuts import render, redirect
from django.http import HttpResponse

# Productos de ejemplo
PRODUCTOS = [
    {"id": 1, "nombre": "Producto A", "precio": 100},
    {"id": 2, "nombre": "Producto B", "precio": 200},
    {"id": 3, "nombre": "Producto C", "precio": 300},
]

# Vista para mostrar la lista de productos
def lista_productos(request):
    return render(request, "comprasenlinea/lista_productos.html", {"productos": PRODUCTOS})

# Vista para agregar un producto al carrito (usando sesión)
def agregar_carrito(request, producto_id):
    carrito = request.session.get("carrito", [])

    # Buscar el producto
    producto = next((p for p in PRODUCTOS if p["id"] == producto_id), None)
    if producto:
        carrito.append(producto)
        request.session["carrito"] = carrito
        return redirect("comprasenlinea:ver_carrito")

    return HttpResponse("Producto no encontrado", status=404)

# Vista para ver el carrito
def ver_carrito(request):
    carrito = request.session.get("carrito", [])
    return render(request, "comprasenlinea/carrito.html", {"carrito": carrito})

# Vista para procesar el pedido
def procesar_pedido(request):
    carrito = request.session.get("carrito", [])
    if not carrito:
        return HttpResponse("El carrito está vacío, no se puede procesar el pedido.")

    # Aquí podrías guardar el pedido en la base de datos
    request.session["carrito"] = []  # Vaciar carrito
    return HttpResponse("Pedido procesado correctamente 🎉")