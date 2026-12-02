from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .services import get_orders, get_order, get_pending_orders

# Create your views here.

@login_required
def orders_list(request):

    result = get_orders(request)

    return render(
        request,
        "orders/index.html",
        {
            "search_ref": result['search_ref'],
            "search_client_id": int(result['search_client_id']) if (result['search_client_id']) else '',
            "search_status": result['search_status'],
            "orders": result['orders'],
            "clients": result['clients'],
            "error": result['error']
        }
    )

@login_required
def order_detail(request, series: str, number: int):

    result = get_order(series, number)

    return render(
        request,
        "orders/detail.html",
        {
            "order": result['order'],
            "error": result['error']
        }
    )

@login_required
def pending_orders(request):

    result = get_pending_orders()

    return render(
        request,
        "orders/pending_orders.html",
        {
            "pending_orders": result['pending_orders'],
            "error": result['error'],
        }
    )