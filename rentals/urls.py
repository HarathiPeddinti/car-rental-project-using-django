from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path('approve/<int:id>/', views.approve_booking, name='approve'),
    path('reject/<int:id>/', views.reject_booking, name='reject'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
]


