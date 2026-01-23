from django.urls import path
from .views import SportList, SportDetail, CourtList, CourtDetail, ReservationList, ReservationDetail, CoachList, CoachDetail

urlpatterns = [
    path('sports/', SportList.as_view()),
    path('sports/<int:pk>/', SportDetail.as_view()),

    path('court/', CourtList.as_view()),
    path('court/<int:pk>/', CourtDetail.as_view()),

    path('reservation/', ReservationList.as_view()),
    path('reservation/<int:pk>/', ReservationDetail.as_view()),

    path('coaches/', CoachList.as_view()),
    path('coaches/<int:pk>/', CoachDetail.as_view()),    
]
