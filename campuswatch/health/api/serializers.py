from rest_framework.serializers import ModelSerializer
from health.models import UserProfile, health

class RoomSerializer(ModelSerializer):
    class Meta:
        model = health
        fields = '__all__'

class UserProfileSerializerV1(ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'name', 'email']

class UserProfileSerializerV2(ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'name', 'email', 'bio']
