from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from .models import Product, Order, OrderItem
from .forms import CheckoutForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def product_list(request):
    products = Product.objects.filter(stock__gt=0).order_by("-created_at")
    return render(request, "store/product_list.html", {"products": products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "store/product_detail.html", {"product": product})

def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    key = str(pk)
    if product.stock < cart.get(key, 0) + 1:
        messages.error(request, "Requested quantity is not available.")
    else:
        cart[key] = cart.get(key, 0) + 1
        request.session["cart"] = cart
        messages.success(request, f"{product.name} added to cart.")
    return redirect("cart")

def cart_view(request):
    cart = request.session.get("cart", {})
    rows, total = [], Decimal("0.00")
    for key, quantity in cart.items():
        product = get_object_or_404(Product, pk=key)
        subtotal = product.price * quantity
        rows.append({"product": product, "quantity": quantity, "subtotal": subtotal})
        total += subtotal
    return render(request, "store/cart.html", {"rows": rows, "total": total})

def remove_from_cart(request, pk):
    cart = request.session.get("cart", {})
    cart.pop(str(pk), None)
    request.session["cart"] = cart
    return redirect("cart")

def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        messages.info(request, "Your cart is empty.")
        return redirect("product_list")
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user if request.user.is_authenticated else None,
                    customer_name=form.cleaned_data["customer_name"],
                    email=form.cleaned_data["email"], address=form.cleaned_data["address"])
                total = Decimal("0.00")
                for key, quantity in cart.items():
                    product = Product.objects.select_for_update().get(pk=key)
                    if quantity > product.stock:
                        messages.error(request, f"Not enough stock for {product.name}.")
                        order.delete()
                        return redirect("cart")
                    OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)
                    product.stock -= quantity
                    product.save(update_fields=["stock"])
                    total += product.price * quantity
                order.total = total
                order.save(update_fields=["total"])
            request.session["cart"] = {}
            return render(request, "store/order_success.html", {"order": order})
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {"customer_name": request.user.get_full_name() or request.user.username, "email": request.user.email}
        form = CheckoutForm(initial=initial)
    return render(request, "store/checkout.html", {"form": form})


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("product_list")
    else:
        form = UserCreationForm()
    return render(request, "store/register.html", {"form": form})
