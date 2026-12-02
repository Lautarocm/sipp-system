from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpRequest
from .services import get_products, get_product

# Create your views here.

@login_required
def products_list(request: HttpRequest):
    
    result = get_products(request)

    return render(
        request,
        "products/index.html",
        {
            "search_id": result['search_id'],
            "search_desc": result['search_desc'],
            "search_family_id": int(result['search_family_id']) if (result['search_family_id']) else '',
            "search_out_of_stock": result['search_out_of_stock'],
            "products": result['products'],
            "families": result['families'],
            "error": result['error']
        }
    )

@login_required
def product_detail(request, ean: int):

    result = get_product(ean)

    return render(
        request,
        "products/detail.html",
        {
            "product": result['product'],
            "error": result['error']
        }
    )