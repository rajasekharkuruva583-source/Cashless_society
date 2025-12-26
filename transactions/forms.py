from django import forms

class TransactionForm(forms.Form):
    amount = forms.DecimalField(max_digits=10, decimal_places=2, min_value=0.01)
    merchant = forms.CharField(max_length=120)
    note = forms.CharField(max_length=200, required=False)
