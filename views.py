from django.shortcuts import render, redirect
from .models import Product, Order

def home(request):
    products = Product.objects.all()
    cart = request.session.get('cart', [])
    return render(request, 'home.html', {'products': products, 'cart_count': len(cart)})

def add_to_cart(request, product_id):
    cart = request.session.get('cart', [])
    if product_id not in cart:
        cart.append(product_id)
    request.session['cart'] = cart
    return redirect('home')

def cart(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)
    return render(request, 'cart.html', {'products': products})

def delivery(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)

    if request.method == 'POST':
        name = request.POST['name']
        address = request.POST['address']
        city = request.POST['city']
        pincode = request.POST['pincode']
        order = Order.objects.create(customer_name=name, address=address, city=city, pincode=pincode)
        order.products.set(products)
        order.save()
        request.session['cart'] = []
        return render(request, 'success.html', {'order': order})

    return render(request, 'delivery.html', {'products': products})
