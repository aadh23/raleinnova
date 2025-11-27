from django.shortcuts import render

def home_view(request):
    return render(request, 'pages/home.html')

def success_view(request):
    return render(request, 'pages/success.html')
from django.shortcuts import render, redirect

def car_form_view(request):
    if request.method == 'POST':
        # (Optional) handle the data here
        return redirect('/cars/#Contactus')  # redirect with anchor
    return render(request, 'cars.html')
