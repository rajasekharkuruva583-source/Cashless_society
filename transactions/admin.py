from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("user", "merchant", "amount", "timestamp", "success")
    list_filter = ("merchant", "success")
    search_fields = ("user__username", "merchant")
