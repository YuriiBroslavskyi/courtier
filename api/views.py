from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.permissions import IsAdminUser, AllowAny 
from .serializers import SportSerializer, CourtSerializer, ReservationSerializer, CoachProfileSerializer
from .models import Sport, Court, Reservation, CoachProfile
from .permissions import IsOwnerOrReadOnly, IsClubAdmin

# GET, POST methods for all items
class SportList(generics.ListCreateAPIView):
    queryset = Sport.objects.all()
    serializer_class = SportSerializer

# GET, PUT, PATCH, DELETE metohds for item
class SportDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Sport.objects.all()
    serializer_class = SportSerializer

class CourtList(generics.ListCreateAPIView):
    queryset = Court.objects.all()
    serializer_class = CourtSerializer

class CourtDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Court.objects.all()
    serializer_class = CourtSerializer

class ReservationList(generics.ListCreateAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

class ReservationDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer    

# CoachProfile
#CoachList: GET is Public, but POST is Admin Only.
class CoachList(generics.ListCreateAPIView):
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsClubAdmin()]

        return [AllowAny()]

    queryset = CoachProfile.objects.all()
    serializer_class = CoachProfileSerializer  

#CoachDetail: GET is Public, but PUT is Owner Only.
class CoachDetail(generics.RetrieveUpdateDestroyAPIView):
    
    permission_classes = [IsOwnerOrReadOnly]
    
    queryset = CoachProfile.objects.all()
    serializer_class = CoachProfileSerializer 