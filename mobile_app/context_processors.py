from mobile_app.models import Cart

def cart_item_count(request):
    count = 0

    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
        if cart:
            count = sum(item.quantity for item in cart.items.all()) #items is related names

    
    return {'item_count':count}