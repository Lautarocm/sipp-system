from services.factusol_api import (FactusolAPI, FactusolAPIError)
from datetime import datetime
from django.http.request import HttpRequest

ORDER_STATUS = {
    "PENDING": "Pendiente",
    "PARTIAL": "Pendiente parcial",
    "CANCELLED": "Cancelada",
    "DELIVERED": "Enviada",
}

def get_orders(request: HttpRequest):

    orders = []
    error = None

    search_ref = request.GET.get("ref", "").strip()
    search_client_id = request.GET.get("client_id", "").strip()
    search_status = request.GET.getlist("status", "")

    api = FactusolAPI()

    clients = {}

    try:

        orders = api.get_orders(search_ref or None, search_client_id or None, search_status or None)

        for c in api.get_clients():
            c['name'] = c['name'].split(" - ")[1] if " - " in c['name'] else c['name']
            clients[c['id']] = c
        
        for o in orders:

            o['date'] = datetime.fromisoformat(o['date'])
            o['client'] = dict(clients[o['client_id']])
            
            o['status'] = ORDER_STATUS[o['status']]
            del o['client_id']

    except FactusolAPIError as e:
        error = str(e)

    return {
        "search_ref": search_ref,
        "search_client_id": search_client_id,
        "search_status": search_status,
        "orders": orders,
        "clients": clients,
        "error": error
    }

def get_order(series: str, number: int):

    order = None
    error = None

    api = FactusolAPI()

    try:
        order = api.get_order(series, number)
        
        order['client'] = api.get_client(order['client_id'])
        del order['client_id']

        order_products = {p['id']:p for p in api.get_products() if p['id'] in [l['product_id'] for l in order['lines']]}

        for l in order['lines']:
            l['product'] = order_products[l['product_id']]
            del l['product_id']

    except FactusolAPIError as e:
        error = str(e)

    return {
        "order": order,
        "error": error
    }

def get_clients():

    clients = []
    error = None

    api = FactusolAPI()

    try:
        clients = api.get_clients()

    except FactusolAPIError as e:
        error = str(e)

    return {
        "clients": clients,
        "error": error
    }

def get_pending_orders():
    
    orders = []
    error = None

    api = FactusolAPI()

    try:
        orders = api.get_pending_orders()
        products = {p['id']: p for p in api.get_products()}
        families = {f['id']: f for f in api.get_families()}
        clients = {}
        
        for c in api.get_clients():
            c['name'] = c['name'].split(" - ")[1] if " - " in c['name'] else c['name']
            clients[c['id']] = c
        
        for o in orders:
            o['client'] = clients[o['client_id']]
            o['date'] = datetime.fromisoformat(o['date'])
            del o['client_id']
            for l in o['lines']:
                product = dict(products[l['product_id']])
                product['family'] = families[product['family_id']] if product['family_id'] else None
                del product['family_id']
                l['product'] = product
                del l['product_id']
                    
                # pending_orders.append({
                #     "order": f"{o['series']}-{o['number']:06d}",
                #     "product": product,
                #     "ordered_qty": l['ordered_qty'],
                #     "pending_qty": l['pending_qty'],
                #     "unit_price": l['unit_price'],
                # })

    except FactusolAPIError as e:
        error = str(e)

    return{
        "pending_orders": sorted(orders, key = lambda o:o['date']),
        "error": error,
    }