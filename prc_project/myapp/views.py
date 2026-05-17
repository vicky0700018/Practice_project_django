# views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Product


# READ
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


# CREATE
def add_product(request):
    if request.method == 'POST':
        Product.objects.create(
            product_name=request.POST['product_name'],
            product_price=request.POST['product_price'],
            product_quantity=request.POST['product_quantity'],
            product_description=request.POST['product_description'],
            product_image=request.FILES['product_image']
        )
        return redirect('product_list')

    return render(request, 'add_product.html')


# UPDATE
def update_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.product_name = request.POST['product_name']
        product.product_price = request.POST['product_price']
        product.product_quantity = request.POST['product_quantity']
        product.product_description = request.POST['product_description']

        if 'product_image' in request.FILES:
            product.product_image = request.FILES['product_image']

        product.save()
        return redirect('product_list')

    return render(request, 'update_product.html', {'product': product})


# DELETE
def delete_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'delete_product.html', {'product': product})