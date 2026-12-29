from django.shortcuts import render, get_object_or_404
from .cart import Cart
from store.models import Product
from django.http import JsonResponse
from django.contrib import messages

def cart_summary(request):
    #get the cart
    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quants
    totals = cart.total()
    return render(request, "cart_summary.html", {"cart_products":cart_products, "quantities":quantities, "totals":totals})

def cart_add(request):
    #get cart
    cart = Cart(request)
    #test for post
    if request.POST.get('action') == 'post':
        # get stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        #lookup product in db
        product = get_object_or_404(Product, id=product_id)
        #save to session
        cart.add(product=product, quantity=product_qty)

        #get cart quantitiy
        cart_quantitiy = cart.__len__()

        #return response
        #response = JsonResponse({'Product Name:': product.name})
        response = JsonResponse({'qty:': cart_quantitiy})
        messages.success(request, ("محصول به سبد خرید شما اضافه شد"))
    
        return response

def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        # get stuff
        product_id = int(request.POST.get('product_id'))
        # call delete function in cart
        cart.delete(product=product_id)
        response = JsonResponse({'product':product_id})
        messages.success(request, ("محصول از سبد خرید شما حذف شد"))
        return response

def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        # get stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))

        cart.update(product=product_id, quantity=product_qty)
        response = JsonResponse({'qty':product_qty})
        messages.success(request, ("سبد خرید شما به روزرسانی شد"))
        return response
        #return redirect('cart_summary')