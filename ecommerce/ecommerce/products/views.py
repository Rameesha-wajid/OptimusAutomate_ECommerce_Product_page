from django.shortcuts import render
from .models import Product, Category  # Added Category import
from django.shortcuts import get_object_or_404

def home(request):
    # 1. Get query parameters from the request
    search = request.GET.get('search')
    category = request.GET.get('category')

    # 2. Start with a base queryset of all products
    products = Product.objects.all()

    # 3. Apply search filter if search query exists
    if search:
        products = products.filter(
            name__icontains=search
        )

    # 4. Apply category filter if category ID exists
    if category:
        products = products.filter(
            category__id=category
        )

    # 5. Fetch all categories to pass to the template (e.g., for a dropdown filter)
    categories = Category.objects.all()

    # 6. Return the rendered response with all context data
    return render(
        request,
        'home.html',
        {
            'products': products,
            'categories': categories,  # Pass categories to your template
        }
    )
def product_detail(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    related_products = Product.objects.filter(

        category=product.category

    ).exclude(

        id=product.id

    )[:4]

    return render(

        request,

        "product_detail.html",

        {

            "product": product,

            "related_products": related_products,

        }

    )