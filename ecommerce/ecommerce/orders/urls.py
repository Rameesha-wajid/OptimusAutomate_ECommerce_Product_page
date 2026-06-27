from django.urls import path

from .views import (
    checkout,
    order_history,
    payment_success,
    payment_cancel,
)

urlpatterns = [

    path(
        'checkout/',
        checkout,
        name='checkout'
    ),

    path(
        'orders/',
        order_history,
        name='orders'
    ),

    path(
        'payment-success/',
        payment_success,
        name='payment_success'
    ),

    path(
        'payment-cancel/',
        payment_cancel,
        name='payment_cancel'
    ),

]