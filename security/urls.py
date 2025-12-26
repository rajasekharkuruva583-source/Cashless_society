from django.urls import path
from .views import crypto_demo_view

urlpatterns = [
    path("crypto-demo/", crypto_demo_view, name="crypto_demo"),
]
