from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.core.mail import send_mail
from .models import Car, Booking
from .forms import BookingForm


# HOME PAGE
@login_required
def home(request):
    cars = Car.objects.filter(available=True)
    form = BookingForm()

    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            car = form.cleaned_data['car']
            date = form.cleaned_data['booking_date']

            if Booking.objects.filter(car=car, booking_date=date, status='Approved').exists():
                messages.error(request, "Car already booked!")
            else:
                booking = form.save(commit=False)
                booking.user = request.user
                booking.status = 'Pending'
                booking.save()

                # email to owner
                send_mail(
                    'New Booking Request',
                    f'Car: {booking.car.name}, Date: {booking.booking_date}',
                    'yourmail@gmail.com',
                    ['owner@gmail.com'],
                    fail_silently=True,
                )

                messages.success(request, "Booking request sent!")

            return redirect('home')

    return render(request, 'index.html', {'cars': cars, 'form': form})


# USER BOOKINGS
@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})


# OWNER DASHBOARD
@staff_member_required
def owner_dashboard(request):
    bookings = Booking.objects.all()
    return render(request, 'owner_dashboard.html', {'bookings': bookings})


# APPROVE
def approve_booking(request, id):
    booking = Booking.objects.get(id=id)
    booking.status = 'Approved'
    booking.save()
    return redirect('owner_dashboard')


# REJECT
def reject_booking(request, id):
    booking = Booking.objects.get(id=id)
    booking.status = 'Rejected'
    booking.save()
    return redirect('owner_dashboard')