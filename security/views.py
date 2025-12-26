
# Create your views here.
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .utils import encrypt_string, decrypt_string

@login_required
def crypto_demo_view(request):
    sample = "Sensitive transaction memo"
    key = request.user.username  # demo only; use a proper secret in production
    encrypted = encrypt_string(sample, key)
    decrypted = decrypt_string(encrypted, key)
    return render(request, "security/crypto_demo.html", {
        "sample": sample,
        "encrypted": encrypted,
        "decrypted": decrypted,
    })
