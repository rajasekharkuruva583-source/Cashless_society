from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.shortcuts import render
from transactions.models import Transaction

@login_required
def home_view(request):
    tx = Transaction.objects.filter(user=request.user)
    total_spend = tx.aggregate(Sum("amount"))["amount__sum"] or 0
    count = tx.aggregate(Count("id"))["id__count"] or 0

    # Simple merchant frequency
    merchants = {}
    for t in tx:
        merchants[t.merchant] = merchants.get(t.merchant, 0) + float(t.amount)

    labels = list(merchants.keys())
    values = list(merchants.values())

    return render(request, "dashboard/home.html", {
        "total_spend": total_spend,
        "count": count,
        "labels": labels,
        "values": values,
    })
