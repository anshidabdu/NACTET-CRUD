from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

# LIST PRODUCTS
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/list.html', {'products': products})


# CREATE PRODUCT
def product_create(request):
    if request.method == "POST":
        name = request.POST['name']
        price = request.POST['price']
        quantity = request.POST['quantity']

        Product.objects.create(
            name=name,
            price=price,
            quantity=quantity
        )
        return redirect('product_list')

    return render(request, 'products/create.html')


# UPDATE PRODUCT
def product_update(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.quantity = request.POST['quantity']
        product.save()

        return redirect('product_list')

    return render(request, 'products/update.html', {'product': product})


# DELETE PRODUCT
def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('product_list')
