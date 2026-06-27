import stripe

from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from django.shortcuts import render, redirect
from cart.models import Cart
from .models import Order
from cart.models import Cart

stripe.api_key = settings.STRIPE_SECRET_KEY


from decimal import Decimal
from django.shortcuts import render, redirect
from cart.models import Cart


@login_required
def checkout(request):

    items = Cart.objects.filter(user=request.user)

    if not items.exists():
        return redirect('/cart/')

    total = Decimal("0")

    for item in items:
        total += item.product.price * item.quantity

    if request.method == "POST":

        order = Order.objects.create(

            user=request.user,

            full_name=request.POST["fullname"],

            email=request.POST["email"],

            phone=request.POST["phone"],

            address=request.POST["address"],

            city=request.POST["city"],

            total_amount=total,

            payment_status="Pending"

        )

        checkout_session = stripe.checkout.Session.create(

            payment_method_types=['card'],

            line_items=[

                {

                    'price_data': {

                        'currency': 'pkr',

                        'product_data': {

                            'name': f'Order #{order.id}',

                        },

                        'unit_amount': int(total * 100),

                    },

                    'quantity': 1,

                }

            ],

            mode='payment',

            success_url='http://127.0.0.1:8000/payment-success/',

            cancel_url='http://127.0.0.1:8000/cart/',

        )

        order.payment_status = "Paid"

        order.save()

        items.delete()

        return redirect(checkout_session.url)

    return render(

        request,

        "checkout.html",

        {

            "items": items,

            "total": total

        }

    )
@login_required
def payment_success(request):

    total = request.session.get('checkout_total')

    session_id = request.session.get('stripe_session_id')

    if total:

        Order.objects.create(

            user=request.user,

            total_amount=total,

            payment_status='Paid'

        )

        Cart.objects.filter(user=request.user).delete()

        del request.session['checkout_total']
        del request.session['stripe_session_id']

    return render(request, 'payment_success.html')


@login_required
def payment_cancel(request):

    return render(request, 'payment_cancel.html')


@login_required
def order_history(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders.html',
        {'orders': orders}
    )