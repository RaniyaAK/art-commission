from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .permissions import IsArtist, IsClient
from .serializers import UserRegisterSerializer
from rest_framework import generics, status

class UserRegisterAPIView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"message": "User registered", "user": {"username": user.username, "role": user.role}}, status=status.HTTP_201_CREATED)

class ArtistDashboard(APIView):
    permission_classes = [IsAuthenticated, IsArtist]
    def get(self, request):
        return Response({"message": f"Hello Artist {request.user.username}"})

class ClientDashboard(APIView):
    permission_classes = [IsAuthenticated, IsClient]
    def get(self, request):
        return Response({"message": f"Hello Client {request.user.username}"})
