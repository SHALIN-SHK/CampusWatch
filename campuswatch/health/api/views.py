from rest_framework.decorators import api_view
from rest_framework.response import Response
from health.models import health,UserProfile
from .serializers import RoomSerializer, UserProfileSerializerV2, UserProfileSerializerV1

@api_view(['GET'])
def getRoutes(request):
    routes = [
        'GET /api',
        'GET /healthproblems',
        'GET /healthproblems/:id',
        'GET /api/<version>/profile',
        'GET /api/<version>/profile/:id'
    ]
    return Response(routes)

@api_view(['GET'])
def getHealths(request):
    healths = health.objects.all()
    serializer = RoomSerializer(healths, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def getHealth(request, pk):
    health2 = health.objects.get(id=pk)
    serializer = RoomSerializer(health2, many=False)
    return Response(serializer.data)

@api_view(['GET'])
def user_profile(request,version, pk):
    # For demonstration, just get the first profile or show a not found error
    try:
        user = UserProfile.objects.get(id=pk)
        if not user:
            return Response({'error': 'No user found.'}, status=404)
    except UserProfile.DoesNotExist:
        return Response({'error': 'User not found.'}, status=404)

    # Use automatic DRF versioning
    if request.version == 'v1':
        serializer = UserProfileSerializerV1(user, many=False)
    elif request.version == 'v2':
        serializer = UserProfileSerializerV2(user, many=False)
    else:
        return Response({'error': 'Unsupported API version.'}, status=400)
    return Response(serializer.data)

@api_view(['GET'])
def user_profiles(request,version):
    # For demonstration, just get the first profile or show a not found error
    try:
        user = UserProfile.objects.all()
        if not user:
            return Response({'error': 'No user found.'}, status=404)
    except UserProfile.DoesNotExist:
        return Response({'error': 'User not found.'}, status=404)

    # Use automatic DRF versioning
    if request.version == 'v1':
        serializer = UserProfileSerializerV1(user, many=True)
    elif request.version == 'v2':
        serializer = UserProfileSerializerV2(user, many=True)
    else:
        return Response({'error': 'Unsupported API version.'}, status=400)
    return Response(serializer.data)

