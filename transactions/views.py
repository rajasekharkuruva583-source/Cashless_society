# mandfdf

# Create your views here.
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import TransactionForm
from .models import Transaction
from security.utils import encrypt_string

@login_required
def create_transaction_view(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            user_key = request.user.username  # demo key
            note = form.cleaned_data.get("note", "")
            encrypted_note = encrypt_string(note, user_key) if note else ""

            Transaction.objects.create(
                user=request.user,
                amount=form.cleaned_data["amount"],
                merchant=form.cleaned_data["merchant"],
                encrypted_note=encrypted_note,
                success=True,
            )
            messages.success(request, "Transaction created securely.")
            return redirect("transactions:list")
    else:
        form = TransactionForm()
    return render(request, "transactions/create.html", {"form": form})

@login_required
def list_transactions_view(request):
    qs = Transaction.objects.filter(user=request.user).order_by("-timestamp")
    return render(request, "transactions/list.html", {"transactions": qs})
