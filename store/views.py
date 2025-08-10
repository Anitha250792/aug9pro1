from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from django.db.models import Q
from django.http import JsonResponse

def product_list(request):
    products = Product.objects.all()

    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    # Filter by price range
    price_min = request.GET.get('price_min')
    price_max = request.GET.get('price_max')
    if price_min:
        products = products.filter(price__gte=price_min)
    if price_max:
        products = products.filter(price__lte=price_max)

    # Filter by rating
    rating = request.GET.get('rating')
    if rating:
        products = products.filter(rating__gte=rating)

    # Sorting
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'popularity':
        products = products.order_by('-popularity')

    categories = Category.objects.filter(parent=None)
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'store/product_list.html', context)
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    cart[str(product.pk)] = cart.get(str(product.pk), 0) + 1
    request.session['cart'] = cart
    return JsonResponse({'message': 'Added to cart', 'cart': cart})

def view_cart(request):
    cart = request.session.get('cart', {})
    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)
    cart_items = []
    total = 0
    for product in products:
        quantity = cart[str(product.pk)]
        total += product.price * quantity
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': product.price * quantity,
        })
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total': total})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    images = product.images.all()
    reviews = product.reviews.all()
    context = {
        'product': product,
        'images': images,
        'reviews': reviews,
    }
    
    return render(request, 'store/product_detail.html', context)
