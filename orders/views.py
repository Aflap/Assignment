from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import TopupOrderForm

def topup_request(request):
    if request.method == 'POST':
        form = TopupOrderForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('topup_request')  # redirect after successful form submission
    else:
        form = TopupOrderForm()
    return render(request, 'orders/topup_form.html', {'form': form})
