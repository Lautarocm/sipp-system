from django.urls import path
from . import views

urlpatterns = [
    path('', views.orders_list, name='orders_list'),
    path(
        '<str:series>/<int:number>',
        views.order_detail,
        name='order_detail'
    ),
    # path(
    #     'pending_orders',
    #     views.pending_orders,
    #     name='pending_orders'
    # )
]