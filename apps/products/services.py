from services.factusol_api import (FactusolAPI, FactusolAPIError)
from django.http import HttpRequest
import json

def get_products(request: HttpRequest):

    products = []
    families = {}
    error = None

    search_id = request.GET.get("id", "").strip()
    search_desc = request.GET.get("desc", "").strip()
    search_family_id = request.GET.get("family_id", "").strip()
    search_out_of_stock = "out_of_stock" in request.GET

    api = FactusolAPI()

    try:
        products.extend(api.get_products(
            search_id or None,
            search_desc or None,
            None if search_family_id == "" else search_family_id,
            search_out_of_stock or None
        ))
        
        families = {int(f['id']): f for f in api.get_families()}

        for p in products:
            
            if p['family_id']:
                p['family'] = families[int(p['family_id'])]
                del p['family_id']

    except FactusolAPIError as e:
        error = str(e)

    return {
        "search_id": search_id,
        "search_desc": search_desc,
        "search_family_id": search_family_id,
        "search_out_of_stock": search_out_of_stock,
        "products": products,
        "families": sorted(families.values(), key=lambda x:x['description']),
        "error": error
    }

def get_product(ean: int):

    product = None
    error = None

    api = FactusolAPI()

    try:
        product = api.get_product(ean)

    except FactusolAPIError as e:
        error = str(e)

    return {
        "product": product,
        "error": error
    }