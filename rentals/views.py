
from django.shortcuts import render, redirect
from .models import Car
from .forms import BookingForm


def home(request):
    cars = Car.objects.filter(available=True)
    form = BookingForm()

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')

    context = {
        'cars': cars,
        'form': form
    }

    return render(request, 'index.html', context)