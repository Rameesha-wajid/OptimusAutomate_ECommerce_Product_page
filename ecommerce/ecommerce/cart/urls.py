from django.urls import path
from .views import add_to_cart, decrease_quantity, increase_quantity, remove_item, view_cart

urlpatterns = [
    path('cart/', view_cart, name='cart'),
    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('increase/<int:cart_id>/',increase_quantity),
    path('decrease/<int:cart_id>/',decrease_quantity),
    path('remove/<int:cart_id>/',remove_item),
]
