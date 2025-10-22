from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('book/<int:flight_id>/', views.book_ticket, name='book'),
    path('status/', views.status_view, name='status'),
    path('cancel/<int:id>/', views.cancel_ticket, name='cancel'),

    # Cashier panel routes
    path('cashier/', views.cashier_panel, name='cashier'),
path('cashier/approve/<int:id>/', views.approve_booking, name='approve_booking'),

    path('cashier/cancel/<int:id>/', views.cancel_booking_by_cashier, name='cancel_booking_by_cashier'),

    # 🛠️ Make sure this is added 👇
    path('add-flight/', views.add_flight, name='add_flight'),
]
