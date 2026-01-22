from rest_framework import serializers
from .models import Court, User, CoachProfile, Reservation, Sport

class SportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sport
        fields = '__all__'

class CourtSerializer(serializers.ModelSerializer):
    court_type = serializers.SlugRelatedField(
        slug_field = 'slug',
        queryset = Sport.objects.all()
    )    
    
    class Meta:
            model = Court
            fields = '__all__'
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'email',
            'first_name',
            'last_name',
            'phone_number',
            'role'
        ]

class CoachProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoachProfile
        fields = '__all__'

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'

