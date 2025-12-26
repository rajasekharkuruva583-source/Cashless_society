from django.urls import path
from .views import create_transaction_view, list_transactions_view

urlpatterns = [
    path("new/", create_transaction_view, name="create"),
    path("list/", list_transactions_view, name="list"),
]
