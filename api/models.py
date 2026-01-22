from django.db import models
from django.contrib.auth.models import AbstractUser

# User model
class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        COACH = "COACH", "Coach"
        CUSTOMER = "CUSTOMER", "Customer"
        
    phone_number = models.CharField(max_length=15)
    
    role = models.CharField(
        max_length=15,
        choices=Role.choices,
        default=Role.CUSTOMER
    )

# Sport model
class Sport(models.Model):
    name = models.CharField(max_length=20)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField()
    icon = models.ImageField(upload_to='sports_icons/')

    def __str__(self):
        return self.name

# Coach model | Many-to-one relation with User model
class CoachProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
    hourly_rate = models.DecimalField(max_digits=6, decimal_places=2)
    is_available = models.BooleanField(default=True)
    pfp = models.ImageField(upload_to='coach_pfps/')
    sports = models.ManyToManyField(Sport)

# Court Model
class Court(models.Model):
    name = models.CharField(max_length=16)
    court_type = models.ForeignKey(Sport, on_delete=models.CASCADE)
    price_per_hour = models.DecimalField(max_digits=6, decimal_places=2)
    is_active = models.BooleanField(default=True)

# Reservation model
class Reservation(models.Model):
    
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        CONFIRMED = "CONFIRMED", "Confirmed"
        CANCELLED = "CANCELLED", "Cancelled"

    court = models.ForeignKey(Court, on_delete = models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    status = models.CharField(
        max_length=12,
        choices=Status.choices,
        default=Status.PENDING
    )