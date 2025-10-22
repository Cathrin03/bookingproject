from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegisterForm, BookingForm, FlightForm
from .models import Flight, Booking


# ------------------- Register View -------------------
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. Please login.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


# ------------------- Login View -------------------
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('cashier')
            else:
                return redirect('home')
        else:
            messages.error(request, "❌ Invalid username or password. Please try again.")
            return redirect('login')  # Stay on login page

    return render(request, 'login.html')


# ------------------- Logout View -------------------
def logout_view(request):
    logout(request)
    return redirect('login')


# ------------------- Home View -------------------
@login_required
def home_view(request):
    if not User.objects.filter(username='cashier1').exists():
        cashier = User.objects.create_user(username="cashier1", password="pass123")
        cashier.is_staff = True
        cashier.save()

    flights = Flight.objects.all().order_by('departure_time')
    return render(request, 'home.html', {'flights': flights})




# ------------------- Book Ticket View -------------------
@login_required
def book_ticket(request, flight_id):
    flight = get_object_or_404(Flight, id=flight_id)

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            seat_count = form.cleaned_data['seat_count']

            if seat_count <= 0:
                messages.error(request, "You must book at least 1 seat.")
                return redirect('book', flight_id=flight.id)

            if seat_count > flight.available_seats:
                messages.error(request, "Not enough seats available.")
                return redirect('book', flight_id=flight.id)
            Booking.objects.create(
                user=request.user,
                flight=flight,
                seat_count=seat_count,
                is_approved=False,
                booking_date=flight.departure_time  # ✅ Set to flight's departure
            )

            messages.success(request, "Booking requested. Waiting for approval.")
            return redirect('status')
    else:
        form = BookingForm()

    return render(request, 'book.html', {'form': form, 'flight': flight})


# ------------------- Cancel Ticket (Passenger) -------------------
@login_required
def cancel_ticket(request, id):
    booking = get_object_or_404(Booking, id=id, user=request.user)

    flight = booking.flight
    if booking.is_approved:
        flight.available_seats += booking.seat_count
        flight.save()

    booking.delete()
    messages.info(request, "Booking cancelled.")
    return redirect('status')


# ------------------- Status View (Passenger) -------------------
@login_required
def status_view(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'status.html', {'bookings': bookings})


# ------------------- Cashier Panel -------------------
@login_required
def cashier_panel(request):
    bookings = Booking.objects.filter(is_approved=False).order_by('booking_date')
    return render(request, 'cashier.html', {'bookings': bookings})


# ------------------- Approve Booking -------------------
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Booking, Flight

@login_required
def approve_booking(request, id):
    # 🔍 Get the booking and associated flight
    booking = get_object_or_404(Booking, id=id)
    flight = booking.flight

    # ⚠️ Already approved? Skip it!
    if booking.is_approved:
        messages.warning(request, "Booking already approved.")
        return redirect('cashier')


    if booking.seat_count > flight.available_seats:
        messages.error(request, "Cannot approve booking. Not enough seats available.")
        return redirect('cashier')

    flight.available_seats -= booking.seat_count
    flight.save()


    booking.is_approved = True
    booking.save()

    messages.success(request, f"Booking approved. {booking.seat_count} seats deducted.")
    return redirect('cashier')

# ------------------ Cancel Booking (Cashier) -------------------
@login_required
def cancel_booking_by_cashier(request, id):
    booking = get_object_or_404(Booking, id=id)

    if booking.is_approved:
        flight = booking.flight
        flight.available_seats += booking.seat_count
        flight.save()

    booking.delete()
    messages.info(request, "Booking cancelled by cashier.")

    return redirect('cashier')



# ------------------- Add New Flight -------------------
@login_required
def add_flight(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Flight added successfully.")
            return redirect('home')
    else:
        form = FlightForm()
    return render(request, 'add_flight.html', {'form': form})

