from .cart import Cart
#create context processorsso our cart can work all on pages
def cart(request):
    #return the default data from our cart
    return {'cart':Cart(request)}