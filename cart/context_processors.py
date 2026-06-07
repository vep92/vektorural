from .models import Cart

def cart_processor(request):
    cart = None
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        session_key = request.session.session_key
        if session_key:
            cart, _ = Cart.objects.get_or_create(session_key=session_key)
    return {
        'cart': cart,
        'cart_count': cart.items.count() if cart else 0,
        'cart_total': cart.total_price() if cart else 0,
    }