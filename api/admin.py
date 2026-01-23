from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Sport, CoachProfile, Court, Reservation

# Register User model
admin.site.register(User, UserAdmin)

# Register custom models
admin.site.register(Sport)
admin.site.register(CoachProfile)
admin.site.register(Court)
admin.site.register(Reservation)
