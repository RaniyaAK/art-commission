from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Artwork
from .serializers import ArtworkSerializer

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def artwork_list_create(request):
    user = request.user

    if request.method == 'GET':
        if user.role == 'artist':
            artworks = Artwork.objects.filter(artist=user)
        else:
            artworks = Artwork.objects.all()

        serializer = ArtworkSerializer(artworks, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        if user.role != 'artist':
            return Response(
                {"error": "Only artists can create artworks."},
                status=403
            )

        serializer = ArtworkSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(artist=user)  # ✅ CORRECT
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


# {
#   "title": "Sunset Drawing",
#   "description": "A beautiful sunset",
#   "price": 1500.50
# }
