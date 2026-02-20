from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
  


class Hostel(models.Model):
    HOUSE_TYPE_CHOICES = [
        ('single', 'Single Room'),
        ('bedsitter', 'Bed Sitter'),
        ('one_bedroom', 'One Bedroom'),
        ('two_bedroom', 'Two Bedroom'),
    ]

    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    amenities = models.TextField()
    image = models.ImageField(upload_to='hostels/', blank=True, null=True)

    # ✅ New field
    house_type = models.CharField(max_length=50, choices=HOUSE_TYPE_CHOICES, default='single')

    def __str__(self):
        return self.name


class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('admin', 'Admin'),
        ('manager', 'Hostel Manager'),
        ('student', 'Student'),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='student')

    def __str__(self):
        return self.username




class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    hostel = models.ForeignKey(Hostel, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    booking_fee = models.DecimalField(max_digits=6, decimal_places=2, default=300)
    payment_status = models.CharField(max_length=20, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.hostel.name}"
