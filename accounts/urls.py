from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import UserRegisterAPIView, ArtistDashboard, ClientDashboard

urlpatterns = [
    path('api/register/', UserRegisterAPIView.as_view(), name='api-register'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/artist-dashboard/', ArtistDashboard.as_view(), name='artist-dashboard'),
    path('api/client-dashboard/', ClientDashboard.as_view(), name='client-dashboard'),
]
