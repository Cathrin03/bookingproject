from django.db import models
from django.contrib.auth.models import User

class Flight(models.Model):
    name = models.CharField(max_length=100)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    total_seats = models.IntegerField()
    available_seats = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.origin} to {self.destination})"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    flight = models.ForeignKey('Flight', on_delete=models.CASCADE)
    seat_count = models.PositiveIntegerField()
    is_approved = models.BooleanField(default=False)
    booking_date = models.DateTimeField()  # ✅ Add this

    def __str__(self):
        return f"{self.user.username} - {self.flight.name}"
